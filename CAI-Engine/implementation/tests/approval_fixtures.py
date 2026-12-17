"""Ephemeral fixture keys; never use an owner signing key in tests."""
import base64
import hashlib
import struct
import time

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from cai_engine import approval
from cai_engine.engine import CAIEngine


def ssh_string(data):
    return struct.pack(">I", len(data)) + data


class LabSigner:
    def __init__(self, directory, *, scopes=None, revoked=False, expired=False):
        self.key = Ed25519PrivateKey.generate()
        self.blob = ssh_string(b"ssh-ed25519") + ssh_string(self.key.public_key().public_bytes_raw())
        now = int(time.time())
        self.registry = directory / "registry.json"
        self.registry.write_bytes(approval.canonical({
            "format": "CAI-LAB-APPROVAL-REGISTRY-1",
            "keys": [{"principal": "ops.garcia", "role": "approver",
                      "public_key": "ssh-ed25519 " + base64.b64encode(self.blob).decode("ascii"),
                      "valid_after": now - 100, "valid_before": now - 1 if expired else now + 3600,
                      "revoked": revoked, "scopes": scopes or ["CORE", "EU", "USA:energy"]}],
        }))

    def engine(self, directory):
        engine = CAIEngine(str(directory), approval_registry=str(self.registry))
        engine.init()
        return engine

    def sign(self, data, namespace=b"cai-approval"):
        context = ssh_string(namespace) + ssh_string(b"") + ssh_string(b"sha512")
        signed = self.key.sign(b"SSHSIG" + context + ssh_string(hashlib.sha512(data).digest()))
        envelope = (b"SSHSIG" + struct.pack(">I", 1) + ssh_string(self.blob) + context
                    + ssh_string(ssh_string(b"ssh-ed25519") + ssh_string(signed)))
        return b"-----BEGIN SSH SIGNATURE-----\n" + base64.b64encode(envelope) + b"\n-----END SSH SIGNATURE-----\n"

    def request(self, engine, action_id, verdict="APPROVE", reason=""):
        data = approval.canonical(engine.approval_request(action_id, verdict, reason))
        return data, self.sign(data)
