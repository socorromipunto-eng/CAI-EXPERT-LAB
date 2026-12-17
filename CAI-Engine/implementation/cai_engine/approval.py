"""Restricted classical approval contract for disposable reference runtimes.

No production trust manifest, human-presence proof, PQ signature or external
anchor. No private keys or external program execution in the engine.
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import struct
from pathlib import Path

NAMESPACE = b"cai-approval"
KEY_TYPE = b"ssh-ed25519"
MAX_REGISTRY = 65536
MAX_STATEMENT = 8192
MAX_SIGNATURE = 4096
MAX_LIFETIME = 300
MAX_KEY_LIFETIME = 366 * 86400


class ApprovalError(ValueError):
    """Closed approval contract refusal."""


def canonical(value: dict) -> bytes:
    # Reference-only JSON byte contract, not RFC 8785.
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def digest(data: bytes) -> str:
    return hashlib.sha384(data).hexdigest()


def read_bounded(path: str | Path, limit: int) -> bytes:
    with open(path, "rb") as source:
        data = source.read(limit + 1)
    if not data or len(data) > limit:
        raise ApprovalError("approval input is empty or exceeds its size limit")
    return data


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ApprovalError("duplicate JSON member")
        result[key] = value
    return result


def decode(data: bytes, limit: int) -> dict:
    if type(data) is not bytes or not data or len(data) > limit:
        raise ApprovalError("invalid approval input size or type")
    try:
        result = json.loads(data.decode("utf-8"), object_pairs_hook=_unique)
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise ApprovalError("invalid approval JSON") from exc
    if not isinstance(result, dict):
        raise ApprovalError("approval JSON must be an object")
    return result


def _fields(obj, keys):
    if not isinstance(obj, dict) or set(obj) != set(keys):
        raise ApprovalError("unexpected approval contract fields")


def _identifier(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", value)


def _ssh_string(data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + data


class _Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0

    def take(self, size):
        end = self.pos + size
        if end > len(self.data):
            raise ApprovalError("truncated SSH signature")
        value = self.data[self.pos:end]
        self.pos = end
        return value

    def u32(self):
        return struct.unpack(">I", self.take(4))[0]

    def string(self):
        return self.take(self.u32())

    def finish(self):
        if self.pos != len(self.data):
            raise ApprovalError("trailing SSH signature data")


def _public_key(blob):
    fields = _Reader(blob)
    if fields.string() != KEY_TYPE:
        raise ApprovalError("unsupported approval key type")
    raw = fields.string()
    fields.finish()
    if len(raw) != 32:
        raise ApprovalError("invalid Ed25519 public key")
    return raw


def _base64(value):
    try:
        return base64.b64decode(value, validate=True)
    except (ValueError, TypeError) as exc:
        raise ApprovalError("invalid approval base64") from exc


def load_registry(path):
    try:
        data = read_bounded(path, MAX_REGISTRY)
    except OSError as exc:
        raise ApprovalError("approval registry unavailable") from exc
    obj = decode(data, MAX_REGISTRY)
    _fields(obj, ("format", "keys"))
    if obj["format"] != "CAI-LAB-APPROVAL-REGISTRY-1" or not isinstance(obj["keys"], list):
        raise ApprovalError("unsupported approval registry")
    if not 1 <= len(obj["keys"]) <= 64:
        raise ApprovalError("invalid approval registry size")
    keys = {}
    principals = set()
    for entry in obj["keys"]:
        _fields(entry, ("principal", "role", "public_key", "valid_after", "valid_before", "revoked", "scopes"))
        if not _identifier(entry["principal"]) or entry["principal"] in principals:
            raise ApprovalError("invalid or duplicate approval principal")
        principals.add(entry["principal"])
        if entry["role"] != "approver" or type(entry["revoked"]) is not bool:
            raise ApprovalError("invalid approval role or revocation flag")
        start, end = entry["valid_after"], entry["valid_before"]
        if type(start) is not int or type(end) is not int or not 0 < end - start <= MAX_KEY_LIFETIME:
            raise ApprovalError("invalid approval key interval")
        scopes = entry["scopes"]
        if (not isinstance(scopes, list) or not scopes
                or any(not isinstance(scope, str) or not re.fullmatch(r"CORE|EU|USA:[a-z_]+", scope)
                       for scope in scopes)
                or len(set(scopes)) != len(scopes)):
            raise ApprovalError("invalid approval scopes")
        key = entry["public_key"]
        if not isinstance(key, str) or not key.startswith("ssh-ed25519 "):
            raise ApprovalError("invalid approval public key")
        blob = _base64(key.split(" ", 1)[1])
        _public_key(blob)
        if blob in keys:
            raise ApprovalError("duplicate approval key")
        keys[blob] = entry
    return digest(data), keys


def check_statement(data, expected, now):
    statement = decode(data, MAX_STATEMENT)
    _fields(statement, (*expected, "statement_id", "signed_at", "not_after"))
    if canonical(statement) != data:
        raise ApprovalError("statement bytes are not canonical")
    if any(type(statement[key]) is not type(val) or statement[key] != val
           for key, val in expected.items()):
        raise ApprovalError("statement does not match current decision, verdict or context")
    identifier = statement["statement_id"]
    if not isinstance(identifier, str) or not re.fullmatch(r"[0-9a-f]{32}", identifier):
        raise ApprovalError("invalid statement id")
    start, end = statement["signed_at"], statement["not_after"]
    if (type(start) is not int or type(end) is not int
            or not start <= now < end or not 0 < end - start <= MAX_LIFETIME):
        raise ApprovalError("approval statement expired or has invalid freshness")
    return statement


def verify_signature(data, signature, keys, scope, statement, now):
    if type(signature) is not bytes or not 0 < len(signature) <= MAX_SIGNATURE:
        raise ApprovalError("missing or oversized SSH signature")
    lines = signature.splitlines()
    if len(lines) < 3 or lines[0] != b"-----BEGIN SSH SIGNATURE-----" or lines[-1] != b"-----END SSH SIGNATURE-----":
        raise ApprovalError("invalid SSH signature armor")
    reader = _Reader(_base64(b"".join(lines[1:-1])))
    if reader.take(6) != b"SSHSIG" or reader.u32() != 1:
        raise ApprovalError("unsupported SSH signature format")
    blob = reader.string()
    public = _public_key(blob)
    if reader.string() != NAMESPACE or reader.string() != b"" or reader.string() != b"sha512":
        raise ApprovalError("wrong SSH approval namespace, reserved field or hash algorithm")
    inner = _Reader(reader.string())
    reader.finish()
    if inner.string() != KEY_TYPE:
        raise ApprovalError("wrong SSH signature key algorithm")
    signed = inner.string()
    inner.finish()
    if len(signed) != 64:
        raise ApprovalError("invalid Ed25519 signature size")
    entry = keys.get(blob)
    if (entry is None or entry["revoked"] or scope not in entry["scopes"]
            or not entry["valid_after"] <= statement["signed_at"] <= now < entry["valid_before"]):
        raise ApprovalError("approval key is not authorized, current and in scope")
    message = (b"SSHSIG" + _ssh_string(NAMESPACE) + _ssh_string(b"")
               + _ssh_string(b"sha512") + _ssh_string(hashlib.sha512(data).digest()))
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    except (ImportError, OSError) as exc:
        raise ApprovalError("SIGNATURES_UNAVAILABLE") from exc
    try:
        Ed25519PublicKey.from_public_bytes(public).verify(signed, message)
    except Exception as exc:
        raise ApprovalError("invalid approval signature") from exc
    return {"principal": entry["principal"], "key_id": digest(blob),
            "statement": statement, "signature": signature.decode("ascii"),
            "statement_sha384": digest(data), "signature_sha384": digest(signature),
            "scope": scope, "authentication": "LAB_CLASSICAL_SSHSIG"}
