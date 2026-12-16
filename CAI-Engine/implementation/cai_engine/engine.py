"""CAI Engine orchestrator.

Implements the execution flow (Architecture.md section 5):
    telemetry ingestion -> normalization/validation -> state evaluation ->
    policy constraint evaluation -> safety gate evaluation ->
    permitted action execution -> evidence generation -> state transition.

State is persisted to a runtime directory so the CLI is stateful across calls:
    <home>/state.json       current state, context facts, pending approvals
    <home>/evidence.jsonl   hash-chained evidence log
"""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
import time
import uuid
from contextlib import suppress
from dataclasses import asdict

from . import approval
from .core import (
    ENTRY_CONDITIONS,
    INITIAL_STATE,
    VALID_TRANSITIONS,
    Action,
    ActionCategory,
    State,
    TelemetryEvent,
    is_finite_number,
)
from .evidence import EvidenceBusyError, EvidenceError, EvidenceLog
from .gates import (
    Decision,
    policy_evaluate,
    requires_human_approval,
    safety_gates,
    summarize,
)


class EngineError(Exception):
    pass


def _runtime_locked(method):
    def wrapped(self, *args, **kwargs):
        try:
            with self.evidence.writer_lock():
                return method(self, *args, **kwargs)
        except EvidenceBusyError as exc:
            raise EngineError("BUSY: evidence writer lock timeout") from exc
        except EvidenceError as exc:
            raise EngineError(str(exc)) from exc
        except OSError as exc:
            raise EngineError(
                "SAFE_HALT: durable operation or snapshot I/O failed; preserve runtime files and recover by replay"
            ) from exc
    wrapped.__name__ = method.__name__
    wrapped.__doc__ = method.__doc__
    return wrapped


def _canonical_json(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def _sha384(value: dict) -> str:
    return hashlib.sha384(_canonical_json(value)).hexdigest()


class CAIEngine:
    DEFAULT_APPROVAL_TTL_SECONDS = 300.0
    DEFAULT_TELEMETRY_MAX_AGE_SECONDS = 300.0
    DEFAULT_TELEMETRY_FUTURE_SKEW_SECONDS = 60.0

    def __init__(self, home: str = "cai_runtime", *, approval_ttl_seconds: float = DEFAULT_APPROVAL_TTL_SECONDS,
                 telemetry_max_age_seconds: float = DEFAULT_TELEMETRY_MAX_AGE_SECONDS,
                 telemetry_future_skew_seconds: float = DEFAULT_TELEMETRY_FUTURE_SKEW_SECONDS,
                 approval_registry: str | None = None):
        for name, value in (("approval_ttl_seconds", approval_ttl_seconds),
                            ("telemetry_max_age_seconds", telemetry_max_age_seconds),
                            ("telemetry_future_skew_seconds", telemetry_future_skew_seconds)):
            if not is_finite_number(value) or value <= 0:
                raise ValueError(f"{name} must be a finite positive number")
        self.home = home
        self.approval_registry = approval_registry
        self.approval_ttl_seconds = float(approval_ttl_seconds)
        self.telemetry_max_age_seconds = float(telemetry_max_age_seconds)
        self.telemetry_future_skew_seconds = float(telemetry_future_skew_seconds)
        self.state_path = os.path.join(home, "state.json")
        self.evidence = EvidenceLog(os.path.join(home, "evidence.jsonl"))
        self._state: dict = {}

    # -- persistence -------------------------------------------------------
    def _replay(self, records: list[dict]) -> dict:
        state = None
        for record in records:
            event = record["event_type"]
            payload = record["payload"]
            if event == "ENGINE_INIT":
                if state is not None:
                    raise EngineError("multiple ENGINE_INIT records; SAFE_HALT")
                state = {"current_state": payload["initial_state"], "facts": {}, "pending": {}}
            elif state is None:
                raise EngineError("evidence has no ENGINE_INIT record; SAFE_HALT")
            elif event == "FACT_SET":
                state.setdefault("facts", {})[payload["fact"]] = payload["value"]
            elif event == "STATE_TRANSITION":
                state["current_state"] = payload["to"]
            elif event.endswith("PENDING_APPROVAL"):
                action_id = (payload.get("action_id") or
                             payload.get("action", {}).get("id"))
                if action_id:
                    state.setdefault("pending", {})[action_id] = payload
            elif event in ("HUMAN_APPROVAL", "HUMAN_DENIAL") or event == "HUMAN_APPROVAL_EXPIRED":
                action_id = payload.get("action_id")
                if action_id:
                    state.setdefault("pending", {}).pop(action_id, None)
            elif event in ("ACTION_EXECUTED", "GOVERNED_DECISION_EXECUTED",
                           "DECISION_AUTHORIZED", "GOVERNED_DECISION_AUTHORIZED"):
                action_id = payload.get("action_id") or payload.get("action", {}).get("id")
                if action_id:
                    state.setdefault("pending", {}).pop(action_id, None)
        if state is None:
            raise EngineError("evidence has no initialization record; SAFE_HALT")
        return state

    def _snapshot_body(self, state: dict, records: list[dict]) -> dict:
        return {
            "format": "CAI-SNAPSHOT-1",
            "state": state,
            "seq": len(records),
            "head_hash": records[-1]["record_hash"],
        }

    def _snapshot_is_valid(self, snapshot: object, records: list[dict]) -> tuple[bool, bool]:
        """Return (valid, behind); a behind snapshot must match an exact log prefix."""
        if not isinstance(snapshot, dict):
            return False, False
        digest = snapshot.get("snapshot_sha384")
        body = {k: v for k, v in snapshot.items() if k != "snapshot_sha384"}
        try:
            if not isinstance(digest, str) or _sha384(body) != digest:
                return False, False
            if body.get("format") != "CAI-SNAPSHOT-1":
                return False, False
            seq = body.get("seq")
            if type(seq) is not int or seq < 1 or seq > len(records):
                return False, False
            prefix = records[:seq]
            expected = self._snapshot_body(self._replay(prefix), prefix)
            if body != expected:
                return False, False
            return True, seq < len(records)
        except (KeyError, TypeError, ValueError, EngineError):
            return False, False

    def _write_snapshot(self, records: list[dict]) -> None:
        os.makedirs(self.home, exist_ok=True)
        body = self._snapshot_body(self._state, records)
        snapshot = {**body, "snapshot_sha384": _sha384(body)}
        encoded = (json.dumps(snapshot, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
        fd, temporary = tempfile.mkstemp(prefix=".state.", suffix=".tmp", dir=self.home)
        try:
            # POSIX mode bits are enforced on Unix. Windows uses the account's
            # inherited filesystem ACL; os.fchmod is not available there.
            if hasattr(os, "fchmod"):
                os.fchmod(fd, 0o600)
            with os.fdopen(fd, "wb", closefd=True) as fh:
                fh.write(encoded)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(temporary, self.state_path)
            if os.name != "nt":
                dir_fd = os.open(self.home, os.O_RDONLY)
                try:
                    os.fsync(dir_fd)
                finally:
                    os.close(dir_fd)
        except Exception:
            with suppress(OSError):
                os.close(fd)
            with suppress(FileNotFoundError):
                os.unlink(temporary)
            raise

    def _append(self, event_type: str, payload: dict) -> dict:
        record = self.evidence.append(event_type, payload)
        records = list(self.evidence.records())
        self._state = self._replay(records)
        if event_type in {
            "ENGINE_INIT", "FACT_SET", "STATE_TRANSITION", "ACTION_PENDING_APPROVAL",
            "GOVERNED_DECISION_PENDING_APPROVAL", "HUMAN_APPROVAL", "HUMAN_DENIAL",
            "ACTION_EXECUTED", "GOVERNED_DECISION_EXECUTED", "DECISION_AUTHORIZED",
            "GOVERNED_DECISION_AUTHORIZED", "HUMAN_APPROVAL_EXPIRED",
        }:
            self._write_snapshot(records)
        return record

    @_runtime_locked
    def _load(self) -> dict:
        if not os.path.exists(self.evidence.path):
            raise EngineError("engine not initialized — run `init` first")
        valid, error = self.evidence.verify()
        if not valid:
            raise EngineError(f"SAFE_HALT: evidence verification failed: {error}")
        records = list(self.evidence.records())
        try:
            replayed = self._replay(records)
        except (KeyError, TypeError, ValueError) as exc:
            raise EngineError("SAFE_HALT: evidence event payload cannot be replayed; preserve runtime files") from exc
        if not os.path.exists(self.state_path):
            self._state = replayed
            self._write_snapshot(records)
            return self._state
        try:
            with open(self.state_path, encoding="utf-8") as fh:
                snapshot = json.load(fh)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise EngineError("SAFE_HALT: snapshot is unreadable; preserve files for recovery") from exc
        snapshot_valid, behind = self._snapshot_is_valid(snapshot, records)
        if not snapshot_valid:
            raise EngineError("SAFE_HALT: snapshot digest or evidence reference mismatch; preserve files")
        if behind:
            # A valid snapshot may lag after a crash or a rejected input event.
            # Replay is the source of truth; do not append a synthetic event or
            # rewrite the snapshot during a read-only status/evaluation call.
            self._state = replayed
            return self._state
        self._state = replayed
        return self._state

    def _save(self) -> None:
        records = list(self.evidence.records())
        if not records:
            raise EngineError("cannot write a snapshot without durable evidence")
        self._write_snapshot(records)

    # -- lifecycle ---------------------------------------------------------
    @_runtime_locked
    def init(self) -> dict:
        # Refuse reinitialization and incomplete runtimes; preserve evidence.
        if os.path.lexists(self.state_path) or os.path.lexists(self.evidence.path):
            raise EngineError("runtime artifacts already exist; preserve them and perform explicit recovery")
        os.makedirs(self.home, exist_ok=True)
        self._state = {"current_state": INITIAL_STATE.value, "facts": {}, "pending": {}}
        initial = {"initial_state": INITIAL_STATE.value}
        if self.approval_registry is not None:
            try:
                registry_digest, _ = approval.load_registry(self.approval_registry)
            except approval.ApprovalError as exc:
                raise EngineError(str(exc)) from exc
            initial.update(runtime_id=uuid.uuid4().hex, approval_registry_sha384=registry_digest)
        self._append("ENGINE_INIT", initial)
        return self._state

    @_runtime_locked
    def status(self) -> dict:
        self._load()
        cur = State(self._state["current_state"])
        return {
            "current_state": cur.value,
            "allowed_transitions": [s.value for s in VALID_TRANSITIONS.get(cur, [])],
            "entry_conditions_next": {
                s.value: ENTRY_CONDITIONS.get(s, []) for s in VALID_TRANSITIONS.get(cur, [])
            },
            "facts": self._state.get("facts", {}),
            "pending_approvals": list(self._state.get("pending", {}).keys()),
            "evidence_records": self.evidence.count(),
        }

    # -- context facts -----------------------------------------------------
    @_runtime_locked
    def set_fact(self, key: str, value: bool) -> dict:
        self._load()
        if not isinstance(key, str) or not key.strip() or type(value) is not bool:
            self._append("FACT_INPUT_REJECTED", {"reason_code": "INVALID_FACT_TYPE"})
            raise EngineError("fact key must be a non-empty string and value must be a boolean")
        self._append("FACT_SET", {"fact": key, "value": bool(value)})
        return {"fact": key, "value": bool(value)}

    # -- telemetry ingestion ----------------------------------------------
    @_runtime_locked
    def ingest(self, data: dict) -> dict:
        self._load()
        if not isinstance(data, dict):
            errors = ["telemetry must be an object"]
            self._append("TELEMETRY_REJECTED", {"errors": errors, "reason_code": "INVALID_INPUT_SHAPE"})
            return {"accepted": False, "errors": errors}
        ev = TelemetryEvent(
            source=data.get("source", ""),
            domain=data.get("domain", ""),
            confidence=data.get("confidence", -1),
            provenance=data.get("provenance", ""),
            timestamp=data.get("timestamp"),
        )
        errors = ev.validate()
        now = time.time()
        if not errors and ev.timestamp is not None:
            if ev.timestamp < now - self.telemetry_max_age_seconds:
                errors.append("telemetry timestamp is stale")
            elif ev.timestamp > now + self.telemetry_future_skew_seconds:
                errors.append("telemetry timestamp is too far in the future")
        if errors:
            self._append("TELEMETRY_REJECTED", {"event_id": ev.id, "errors": errors})
            return {"accepted": False, "id": ev.id, "errors": errors}
        self._append("TELEMETRY_ACCEPTED", {"event": asdict(ev)})
        return {"accepted": True, "id": ev.id}

    # -- action proposal (policy -> safety -> oversight) -------------------
    def _build_action(self, data: dict) -> Action:
        if not isinstance(data, dict):
            raise EngineError("action must be an object")
        allowed = {"category", "description", "target", "ot_level", "blast_radius", "destructive",
                   "ai_assisted", "ai_confidence", "ai_explainable", "affects_privileged_accounts", "id"}
        if any(key not in allowed for key in data):
            raise EngineError("action contains an unknown field")
        try:
            cat = ActionCategory(data["category"])
        except (KeyError, ValueError):
            raise EngineError(
                f"invalid or missing 'category' (allowed: {[c.value for c in ActionCategory]})")
        action = Action(
            category=cat,
            description=data.get("description", ""),
            target=data.get("target", ""),
            ot_level=data.get("ot_level"),
            blast_radius=data.get("blast_radius", 0),
            destructive=data.get("destructive", False),
            ai_assisted=data.get("ai_assisted", False),
            ai_confidence=data.get("ai_confidence", 1.0),
            ai_explainable=data.get("ai_explainable", True),
            affects_privileged_accounts=data.get("affects_privileged_accounts", False),
        )
        errors = action.validate()
        if errors:
            raise EngineError("invalid action: " + "; ".join(errors))
        return action

    @_runtime_locked
    def evaluate(self, action: Action) -> dict:
        """Run policy + safety + oversight for an action WITHOUT side effects.

        Returns the gate results, the combined decision and whether human
        approval is required. Used by `propose()` and by the governed-agent
        layer so a regulatory layer can be combined before anything is
        recorded or executed.
        """
        self._load()
        errors = action.validate()
        if errors:
            raise EngineError("invalid action: " + "; ".join(errors))
        cur = State(self._state["current_state"])
        pol = policy_evaluate(action, cur)
        gates = safety_gates(action)
        all_results = [pol] + gates
        decision = summarize(all_results)
        needs_human = requires_human_approval(action, cur, all_results)
        return {
            "action": asdict(action),
            "state": cur.value,
            "gate_results": [asdict(g) for g in all_results],
            "decision": decision.value,
            "requires_human_approval": needs_human,
        }

    @_runtime_locked
    def commit(self, action_id: str, record: dict,
               blocked_event: str = "ACTION_BLOCKED",
               pending_event: str = "ACTION_PENDING_APPROVAL",
               executed_event: str = "ACTION_EXECUTED") -> dict:
        """Record an executed governance decision; no external action is dispatched."""
        decision = record["decision"]
        needs_human = record["requires_human_approval"]
        if decision == Decision.DENY.value:
            self._append(blocked_event, record)
            return {"status": "BLOCKED", **record}
        if needs_human:
            self._load()
            revision = max(r["seq"] for r in self.evidence.records()
                           if r["event_type"] in ("ENGINE_INIT", "STATE_TRANSITION", "FACT_SET"))
            created_at = time.time()
            pending_record = {**record, "action_id": action_id, "created_at": created_at,
                              "expires_at": created_at + self.approval_ttl_seconds,
                              "approval_ttl_seconds": self.approval_ttl_seconds,
                              "approval_state_revision": revision}
            self._append(pending_event, pending_record)
            return {"status": "PENDING_APPROVAL", "action_id": action_id, **record}
        self._append(executed_event, {**record, "action_id": action_id, "approved_by": None,
                                      "effect": "none_by_reference_engine"})
        return {"status": "EXECUTED", "action_id": action_id, **record}

    @_runtime_locked
    def propose(self, data: dict) -> dict:
        try:
            action = self._build_action(data)
            record = self.evaluate(action)
        except (EngineError, TypeError, ValueError, OverflowError) as exc:
            self._append("ACTION_INPUT_REJECTED", {
                "reason_code": "INVALID_ACTION", "error_type": type(exc).__name__})
            raise EngineError("action rejected: " + str(exc)) from exc
        return self.commit(action.id, record)

    def _approval_context(self, action_id, verdict, reason):
        self._load()
        record = self._state.get("pending", {}).get(action_id)
        if record is None:
            raise EngineError(f"no pending action with id {action_id}")
        if verdict not in ("APPROVE", "DENY") or not isinstance(reason, str) or len(reason) > 256:
            raise EngineError("invalid approval verdict or reason")
        if any(ord(c) < 32 or ord(c) > 126 for c in reason):
            raise EngineError("approval reason must use printable ASCII")
        records = list(self.evidence.records())
        initial = records[0]["payload"]
        if not self.approval_registry or "runtime_id" not in initial:
            raise EngineError("approval registry not pinned; initialize a new laboratory runtime")
        try:
            registry_digest, keys = approval.load_registry(self.approval_registry)
        except approval.ApprovalError as exc:
            raise EngineError(str(exc)) from exc
        if registry_digest != initial.get("approval_registry_sha384"):
            raise EngineError("approval registry changed; stop and reprovision the laboratory")
        # Bind to the latest lifecycle/fact revision, even if values later return
        # to their previous state. Rejected attempts do not change this revision.
        revision = max(r["seq"] for r in records
                       if r["event_type"] in ("ENGINE_INIT", "STATE_TRANSITION", "FACT_SET"))
        if record.get("approval_state_revision") != revision:
            raise EngineError("state or fact revision changed since proposal; resubmit")
        scope = record.get("jurisdiction", "CORE")
        if scope == "USA":
            from .usa_sectors import resolve
            proposal = record.get("approval_context", {}).get("proposal", {})
            sector = resolve(proposal.get("context", {}).get("sector", ""))
            if sector is None:
                raise EngineError("unclassified USA approval scope; resubmit")
            scope = "USA:" + sector.key
        expected = {
            "format": "CAI-LAB-APPROVAL-1", "runtime_id": initial["runtime_id"],
            "registry_sha384": registry_digest, "action_id": action_id,
            "decision_sha384": _sha384(record), "state_revision": revision,
            "state_sha384": _sha384({"current_state": self._state["current_state"],
                                     "facts": self._state["facts"]}),
            "scope": scope, "verdict": verdict, "reason": reason,
        }
        return expected, record, records, keys

    @_runtime_locked
    def approval_request(self, action_id: str, verdict: str, reason: str = "", *, include_review=False) -> dict:
        expected, record, _, _ = self._approval_context(action_id, verdict, reason)
        now = time.time()
        expiry = record.get("expires_at")
        if not is_finite_number(expiry) or now >= expiry:
            raise EngineError("pending approval is expired or lacks a valid expiry")
        not_after = min(int(expiry), int(now) + approval.MAX_LIFETIME)
        if not_after <= now:
            raise EngineError("pending approval expires too soon; resubmit")
        statement = {**expected, "statement_id": uuid.uuid4().hex,
                     "signed_at": int(now), "not_after": not_after}
        return {"statement": statement, "pending_record": record} if include_review else statement

    def _authenticate(self, action_id, verdict, data, signature):
        try:
            statement = approval.decode(data, approval.MAX_STATEMENT)
            expected, record, records, keys = self._approval_context(
                action_id, verdict, statement.get("reason"))
            now = time.time()
            statement = approval.check_statement(data, expected, now)
            if statement["signed_at"] < int(record["created_at"]):
                raise approval.ApprovalError("statement predates pending decision")
            if statement["not_after"] > record["expires_at"]:
                raise approval.ApprovalError("statement exceeds pending decision expiry")
            if any(r["event_type"] in ("HUMAN_APPROVAL", "HUMAN_DENIAL")
                   and r["payload"].get("authentication", {}).get("statement", {}).get("statement_id")
                   == statement["statement_id"] for r in records):
                raise approval.ApprovalError("REPLAY: approval statement already consumed")
            return approval.verify_signature(data, signature, keys, expected["scope"], statement, now)
        except (EngineError, KeyError, TypeError, ValueError, RecursionError, OverflowError) as exc:
            self._append("HUMAN_APPROVAL_REJECTED", {
                "action_id": action_id, "reason": str(exc), "verdict": verdict})
            raise EngineError("approval authentication failed: " + str(exc)) from exc

    @_runtime_locked
    def approve(self, action_id: str, statement: bytes, signature: bytes | None = None) -> dict:
        self._load()
        pending = self._state.get("pending", {})
        if action_id not in pending:
            self._append("HUMAN_APPROVAL_REJECTED", {"reason": "no pending action; possible replay",
                                                     "verdict": "APPROVE"})
            raise EngineError(f"no pending action with id {action_id}")
        record = pending[action_id]
        expires_at = record.get("expires_at")
        if not is_finite_number(expires_at) or time.time() >= expires_at:
            self._append("HUMAN_APPROVAL_EXPIRED", {"action_id": action_id,
                                                     "expired_at": time.time(),
                                                     "expires_at": expires_at})
            raise EngineError("pending approval is expired or lacks a valid expiry; resubmit the proposal")
        authenticated = self._authenticate(action_id, "APPROVE", statement, signature)
        approver = authenticated["principal"]
        expected_state = record.get("state", record.get("cai_engine", {}).get("state"))
        try:
            if expected_state != self._state["current_state"]:
                raise EngineError("state changed since proposal; submit a new proposal")
            if record.get("decision") not in (Decision.ALLOW.value, Decision.ESCALATE.value):
                raise EngineError("pending record has no admissible original decision")
            if "jurisdiction" in record:
                context = record.get("approval_context")
                if not isinstance(context, dict):
                    raise EngineError("legacy governed proposal lacks revalidation context; resubmit")
                from .governed_agent import GovernedAgent
                refreshed = GovernedAgent(self).evaluate_proposal(
                    context["proposal"], jurisdiction=context["jurisdiction"])
            else:
                refreshed = self.evaluate(Action(**record["action"]))
            if refreshed["decision"] == Decision.DENY.value:
                raise EngineError("current policy or safety gate denies this approval")
            latest = self._load()
            if latest["current_state"] != expected_state or latest.get("pending", {}).get(action_id) != record:
                raise EngineError("proposal or state changed during revalidation; resubmit")
            if time.time() >= expires_at:
                raise EngineError("pending approval expired during revalidation; resubmit the proposal")
            # Repeat verification against current context, key window and trust bytes.
            authenticated = self._authenticate(action_id, "APPROVE", statement, signature)
        except (EngineError, KeyError, TypeError, ValueError) as exc:
            if time.time() >= expires_at:
                self._append("HUMAN_APPROVAL_EXPIRED", {
                    "action_id": action_id,
                    "expired_at": time.time(),
                    "expires_at": expires_at,
                })
                raise EngineError("pending approval expired during revalidation; resubmit the proposal") from exc
            self._append("HUMAN_APPROVAL_REJECTED", {
                "action_id": action_id, "reason": str(exc),
                "current_state": self._state["current_state"], "approved_by": approver})
            raise EngineError("approval revalidation failed: " + str(exc)) from exc
        # Only consume the pending proposal after successful revalidation.
        record = {**record, "approval_revalidation": refreshed}
        self._append("HUMAN_APPROVAL", {"action_id": action_id, "approved_by": approver,
                                         "authentication": authenticated})
        self._append("ACTION_EXECUTED", {**record, "action_id": action_id, "approved_by": approver,
                                         "effect": "none_by_reference_engine"})
        return {"status": "EXECUTED", "action_id": action_id, "approved_by": approver}

    @_runtime_locked
    def deny(self, action_id: str, statement: bytes, signature: bytes | None = None) -> dict:
        self._load()
        record = self._state.get("pending", {}).get(action_id)
        if record is None:
            self._append("HUMAN_APPROVAL_REJECTED", {"reason": "no pending action; possible replay",
                                                     "verdict": "DENY"})
            raise EngineError(f"no pending action with id {action_id}")
        expiry = record.get("expires_at")
        if not is_finite_number(expiry) or time.time() >= expiry:
            self._append("HUMAN_APPROVAL_EXPIRED", {"action_id": action_id,
                         "expired_at": time.time(), "expires_at": expiry})
            raise EngineError("pending approval is expired")
        authenticated = self._authenticate(action_id, "DENY", statement, signature)
        self._append("HUMAN_DENIAL", {
            "action_id": action_id, "denied_by": authenticated["principal"],
            "reason": authenticated["statement"]["reason"], "authentication": authenticated})
        return {"status": "DENIED_BY_HUMAN", "action_id": action_id}

    # -- state transition --------------------------------------------------
    @_runtime_locked
    def transition(self, target_name: str) -> dict:
        self._load()
        cur = State(self._state["current_state"])
        try:
            target = State(target_name.upper())
        except ValueError:
            raise EngineError(f"unknown state '{target_name}' (states: {[s.value for s in State]})")

        if target not in VALID_TRANSITIONS.get(cur, []):
            self._append("TRANSITION_BLOCKED",
                         {"from": cur.value, "to": target.value, "reason": "invalid transition"})
            return {"status": "BLOCKED", "from": cur.value, "to": target.value,
                    "reason": f"{cur.value} -> {target.value} is not a valid transition"}

        facts = self._state.get("facts", {})
        missing = [c for c in ENTRY_CONDITIONS.get(target, []) if not facts.get(c)]
        if missing:
            self._append("TRANSITION_BLOCKED",
                         {"from": cur.value, "to": target.value, "unmet_entry_conditions": missing})
            return {"status": "BLOCKED", "from": cur.value, "to": target.value,
                    "unmet_entry_conditions": missing}

        self._append("STATE_TRANSITION", {"from": cur.value, "to": target.value})
        return {"status": "OK", "from": cur.value, "to": target.value}

    # -- audit -------------------------------------------------------------
    @_runtime_locked
    def verify(self) -> dict:
        ok, err = self.evidence.verify()
        if not ok:
            try:
                count = self.evidence.count()
            except (OSError, UnicodeError, ValueError):
                count = None
            return {"integrity_ok": False, "error": err, "records": count}
        records = list(self.evidence.records())
        try:
            self._replay(records)
        except (EngineError, KeyError, TypeError, ValueError):
            return {"integrity_ok": False, "error": "evidence event payload cannot be replayed",
                    "records": len(records)}
        try:
            with open(self.state_path, encoding="utf-8") as fh:
                snapshot = json.load(fh)
            snapshot_ok, _ = self._snapshot_is_valid(snapshot, records)
        except (OSError, UnicodeError, json.JSONDecodeError):
            snapshot_ok = False
        if not snapshot_ok:
            return {"integrity_ok": False, "error": "snapshot missing, stale, or inconsistent with evidence",
                    "records": len(records)}
        # A valid lagging snapshot is recoverable from the hash-verified log.
        # This check remains local-only and cannot prove completeness or origin.
        return {"integrity_ok": True, "error": None, "records": len(records)}

    @_runtime_locked
    def report(self) -> str:
        self._load()
        lines = ["# CAI-Engine — Execution & Assurance Report", ""]
        lines.append(f"- Current state: **{self._state['current_state']}**")
        lines.append(f"- Context facts: {self._state.get('facts', {})}")
        lines.append(f"- Pending approvals: {list(self._state.get('pending', {}).keys())}")
        ok, err = self.evidence.verify()
        lines.append(f"- Evidence integrity: {'OK (chain verified)' if ok else 'FAILED — ' + str(err)}")
        lines.append("")
        lines.append("## Evidence log (hash-chained)")
        lines.append("")
        lines.append("| seq | event | detail |")
        lines.append("|----:|-------|--------|")
        for rec in self.evidence.records():
            p = rec.get("payload", {})
            detail = ""
            et = rec.get("event_type", "")
            if et in ("STATE_TRANSITION", "TRANSITION_BLOCKED"):
                detail = f"{p.get('from','')} -> {p.get('to','')} {p.get('reason','') or p.get('unmet_entry_conditions','')}"
            elif et.startswith("GOVERNED"):
                reg = p.get("regulatory", {})
                juris = p.get("jurisdiction", "")
                label = reg.get("label", "")
                sector = reg.get("sector", "")
                tag = f"{juris}:{label}" + (f"/{sector}" if sector else "")
                a = p.get("action", {})
                detail = (f"AI[{p.get('ai_system','')}] {tag} "
                          f"{a.get('category','')} decision={p.get('decision','')}")
            elif et.startswith("ACTION") or et.startswith("DECISION_AUTHORIZED") or et.startswith("GOVERNED_DECISION_AUTHORIZED") or et == "HUMAN_APPROVAL":
                a = p.get("action", {})
                detail = f"{a.get('category','')} '{a.get('description','')}' decision={p.get('decision','')}"
                if p.get("approved_by"):
                    detail += f" approved_by={p['approved_by']}"
                if p.get("action_id") and not a:
                    detail = f"action_id={p.get('action_id')} by={p.get('approved_by','')}"
            elif et.startswith("TELEMETRY"):
                detail = f"{p.get('event',{}).get('domain','')} {p.get('errors','')}"
            elif et == "FACT_SET":
                detail = f"{p.get('fact','')}={p.get('value','')}"
            lines.append(f"| {rec.get('seq','')} | {et} | {detail} |")
        return "\n".join(lines)
