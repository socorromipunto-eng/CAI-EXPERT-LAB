"""CHG-CAI-ASSURANCE-006 negative and positive laboratory verification."""
import base64
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from cai_engine import approval
from cai_engine.cli import build_parser, main
from cai_engine.engine import CAIEngine, EngineError
from cai_engine.governed_agent import GovernedAgent
from tests.approval_fixtures import LabSigner


def proposal(sector="energy", **context):
    return {"jurisdiction": "USA", "context": {"sector": sector, **context},
            "ai": {"confidence": 0.97, "explainable": True, "explanation": "fixture",
                   "provenance": "synthetic", "drift_score": 0.01},
            "action": {"category": "OBSERVE", "description": "fixture observation"}}


class Assurance006(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.signer = LabSigner(self.root)
        self.engine = self.signer.engine(self.root / "rt")

    def pending(self, engine=None, sector="energy"):
        engine = engine or self.engine
        result = GovernedAgent(engine).govern(proposal(sector))
        self.assertEqual(result["status"], "PENDING_APPROVAL")
        return result["action_id"]

    def refusal(self, action_id, data, sig=None, engine=None, verdict="APPROVE"):
        engine = engine or self.engine
        with self.assertRaises(EngineError):
            (engine.approve if verdict == "APPROVE" else engine.deny)(action_id, data, sig)
        self.assertIn(action_id, engine.status()["pending_approvals"])
        self.assertFalse(any(r["event_type"] in ("HUMAN_APPROVAL", "HUMAN_DENIAL", "ACTION_EXECUTED")
                             for r in engine.evidence.records()))

    def test_unclassified_never_noncritical(self):
        for sector in ("", "unknown", "none", "corporate_it"):
            with self.subTest(sector=sector):
                result = GovernedAgent(self.engine).govern(proposal(sector))
                self.assertEqual(result["status"], "EXECUTED")
                self.assertEqual(result["regulatory"]["label"], "UNCLASSIFIED")
                self.assertEqual(result["regulatory"]["consequence"], "UNKNOWN")

    def test_unclassified_high_impact_blocks(self):
        variants = [{"safety_component": True}, {"affects_essential_services": True},
                    {"biometric": True}, {"law_enforcement": True}]
        for context in variants:
            with self.subTest(context=context):
                result = GovernedAgent(self.engine).govern(proposal("", **context))
                self.assertEqual(result["status"], "BLOCKED")
        for field, value in (("ot_level", 0), ("destructive", True),
                             ("affects_privileged_accounts", True), ("blast_radius", 26),
                             ("category", "CONTAINMENT")):
            with self.subTest(field=field):
                data = proposal("")
                data["action"][field] = value
                result = GovernedAgent(self.engine).govern(data)
                self.assertEqual(result["status"], "BLOCKED")

    def test_unknown_drift_and_confidence_boundaries(self):
        for conf, drift, status in ((0.8, 0.15, "EXECUTED"), (0.799, 0.15, "BLOCKED"),
                                    (0.8, 0.15001, "BLOCKED")):
            data = proposal("")
            data["ai"].update(confidence=conf, drift_score=drift)
            self.assertEqual(GovernedAgent(self.engine).govern(data)["status"], status)

    def test_valid_scope_and_evidence(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        result = self.engine.approve(aid, data, sig)
        self.assertEqual(result["approved_by"], "ops.garcia")
        proof = list(self.engine.evidence.records())[-2]["payload"]["authentication"]
        self.assertEqual(proof["statement_sha384"], approval.digest(data))
        self.assertEqual(proof["signature_sha384"], approval.digest(sig))
        self.assertEqual(proof["scope"], "USA:energy")
        self.assertTrue(self.engine.verify()["integrity_ok"])

    def test_unsigned_name_cannot_approve_or_deny(self):
        aid = self.pending()
        self.refusal(aid, "fixture-operator")
        self.refusal(aid, "fixture-operator", verdict="DENY")

    def test_wrong_namespace_and_signature(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        self.refusal(aid, data, self.signer.sign(data, b"git"))
        self.refusal(aid, data, sig.replace(b"SSH SIGNATURE", b"BAD SIGNATURE"))

    def test_invalid_crypto_and_unregistered_key(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        lines = sig.splitlines()
        raw = bytearray(base64.b64decode(lines[1]))
        raw[-1] ^= 1
        forged = lines[0] + b"\n" + base64.b64encode(raw) + b"\n" + lines[2]
        self.refusal(aid, data, forged)
        directory = self.root / "other-key"
        directory.mkdir()
        stranger = LabSigner(directory)
        self.refusal(aid, data, stranger.sign(data))

    def test_cli_roundtrip_no_overwrite(self):
        aid = self.pending()
        req = self.root / "request.json"
        sig = self.root / "request.sig"
        args = ["--home", self.engine.home, "--approval-registry", str(self.signer.registry)]
        with redirect_stdout(StringIO()):
            self.assertEqual(main([*args, "approval-request", aid, "APPROVE", "--out", str(req)]), 0)
            original = req.read_bytes()
            self.assertEqual(main([*args, "approval-request", aid, "APPROVE", "--out", str(req)]), 2)
            self.assertEqual(req.read_bytes(), original)
            sig.write_bytes(self.signer.sign(original))
            self.assertEqual(main([*args, "approve", aid, "--statement", str(req), "--signature", str(sig)]), 0)
        self.assertEqual(self.engine.status()["pending_approvals"], [])

    def test_signed_statement_expires_before_pending(self):
        aid = self.pending()
        obj = self.engine.approval_request(aid, "APPROVE")
        obj["not_after"] = obj["signed_at"] + 1
        data = approval.canonical(obj)
        with patch("cai_engine.engine.time.time", return_value=obj["not_after"] + 1):
            self.refusal(aid, data, self.signer.sign(data))

    def test_signed_decision_swap_and_verdict_swap(self):
        aid = self.pending()
        other = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        self.refusal(other, data, sig)
        self.refusal(aid, data, sig, verdict="DENY")

    def test_cross_runtime_replay(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        other = self.signer.engine(self.root / "other")
        other_id = self.pending(other)
        self.refusal(other_id, data, sig, engine=other)

    def test_consumed_statement_rejected_once_only(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        self.engine.approve(aid, data, sig)
        with self.assertRaises(EngineError):
            self.engine.approve(aid, data, sig)
        self.assertEqual(sum(r["event_type"] == "HUMAN_APPROVAL" for r in self.engine.evidence.records()), 1)

    def test_state_revision_restored_still_invalid(self):
        self.engine.set_fact("assets_discovered", False)
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        self.engine.set_fact("assets_discovered", True)
        self.engine.set_fact("assets_discovered", False)
        self.refusal(aid, data, sig)
        with self.assertRaises(EngineError):
            self.engine.approval_request(aid, "APPROVE")

    def test_modified_registry_rejected(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        self.signer.registry.write_bytes(self.signer.registry.read_bytes() + b"\n")
        self.refusal(aid, data, sig)

    def test_expired_revoked_and_scope_rejected(self):
        for i, settings in enumerate(({"expired": True}, {"revoked": True}, {"scopes": ["EU"]})):
            with self.subTest(settings=settings):
                root = self.root / str(i)
                root.mkdir()
                signer = LabSigner(root, **settings)
                engine = signer.engine(root / "rt")
                aid = self.pending(engine)
                data, sig = signer.request(engine, aid)
                self.refusal(aid, data, sig, engine=engine)

    def test_noncanonical_duplicate_wrong_type_and_expiry(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        self.refusal(aid, data + b"\n", self.signer.sign(data + b"\n"))
        duplicate = data[:-1] + b',"reason":""}'
        self.refusal(aid, duplicate, self.signer.sign(duplicate))
        obj = json.loads(data)
        obj["state_revision"] = bool(obj["state_revision"])
        modified = approval.canonical(obj)
        self.refusal(aid, modified, self.signer.sign(modified))
        obj = json.loads(data)
        obj["not_after"] = obj["signed_at"]
        modified = approval.canonical(obj)
        self.refusal(aid, modified, self.signer.sign(modified))
        self.refusal(aid, data + b" ", sig)

    def test_no_registry_and_provider_failure(self):
        old = CAIEngine(str(self.root / "old"))
        old.init()
        aid = self.pending(old)
        with self.assertRaises(EngineError):
            old.approval_request(aid, "APPROVE")
        self.refusal(aid, b"{}", engine=old)
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid)
        with patch.dict("sys.modules", {"cryptography.hazmat.primitives.asymmetric.ed25519": None}):
            self.refusal(aid, data, sig)

    def test_deny_signed_reason_and_cli_no_name_fallback(self):
        aid = self.pending()
        data, sig = self.signer.request(self.engine, aid, "DENY", "fixture refusal")
        result = self.engine.deny(aid, data, sig)
        self.assertEqual(result["status"], "DENIED_BY_HUMAN")
        self.assertEqual(list(self.engine.evidence.records())[-1]["payload"]["reason"], "fixture refusal")
        with self.assertRaises(SystemExit):
            build_parser().parse_args(["approve", aid, "--by", "fixture-operator"])


if __name__ == "__main__":
    unittest.main()
