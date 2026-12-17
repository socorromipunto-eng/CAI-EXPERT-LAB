# Laboratory approval ceremony — CHG-CAI-ASSURANCE-006

**Scope:** disposable, private non-commercial synthetic evaluation only.
No real assets, credentials, operator directory, deployment or external
actuation. This is a classical reference verifier, not the approved
post-quantum security profile or a verified human identity system.

## Authentication and trust boundary

```mermaid
flowchart LR
    P["Governed client: synthetic proposal"] --> G["Policy and scope gates"]
    G -->|DENY| B["Blocked decision"]
    G -->|Review needed| Q["Pending decision + TTL + state revision"]
    R["Locally pinned public-key registry"] --> V["In-process signature verifier"]
    Q --> S["Canonical statement + full review record"]
    S --> H["Separate laboratory signer"]
    H -->|SSHSIG cai-approval| V
    Q --> V
    V -->|Invalid, stale, wrong scope| X["Rejected evidence"]
    V -->|Valid| C["Revalidation and durable consumption"]
    C --> L["Local evidence only"]
    L -.-> A["External anchor and actuator enforcement: NOT IMPLEMENTED"]
```

A trusted administrator, independent of the governed client, provisions a
public registry outside the runtime and repository. The registry is a local
trust assumption; its SHA-384 digest and a runtime ID are pinned at init.
A new runtime is necessary to change authority. The private approval key must
not be the owner's Git signing key. Do not distribute it to the engine or AI.
Use OS access controls to separate the signer and restricted client; this
package does not implement those controls. For review use a freshly generated
fixture key, not an existing credential.

Registry JSON fields (placeholders are deliberately not a usable registry):

```json
{
  "format": "CAI-LAB-APPROVAL-REGISTRY-1",
  "keys": [
    {
      "principal": "lab-approver-1",
      "role": "approver",
      "public_key": "ssh-ed25519 REPLACE_WITH_PUBLIC_KEY_BLOB",
      "valid_after": 0,
      "valid_before": 1,
      "revoked": false,
      "scopes": ["USA:energy"]
    }
  ]
}
```

Use only the first two whitespace-separated tokens of the fixture OpenSSH
public key. Times are integer UTC Unix seconds; set reviewed start/end times
for the exercise (maximum 366 days). A principal has one key; scope strings
are CORE, EU or USA followed by a colon and canonical sector key. Keys with
the same principal or public blob are refused. Principal strings are
restricted and cannot be self-asserted during approval.

## Procedure

Use an existing Python environment with the pinned optional cryptography
provider from pyproject.toml. Select fresh paths outside the Git checkout.
Use a separately controlled key with an interactive passphrase. The examples
below use PowerShell variables; identify paths before execution. No secret
is passed to the Python engine.

```powershell
# Assign reviewed paths for YOUR disposable lab. Do not reuse existing runtime.
$runtimePath = "C:\CAI-Lab\runtime-new"
$registry = "C:\CAI-Lab\registry.json"
$request = "C:\CAI-Lab\decision.json"
$key = "C:\CAI-Lab\fixture-approver"
# Provision the public registry first, using the format above.
python -m cai_engine --home $runtimePath --approval-registry $registry init
python -m cai_engine --home $runtimePath govern examples/usa_energy.json
# Copy the PENDING_APPROVAL action_id from an eligible USA energy fixture.
$id = Read-Host "Pending action_id"
python -m cai_engine --home $runtimePath --approval-registry $registry approval-request $id APPROVE --out $request
# STOP: inspect the printed full pending record and exact request bytes.
# Sign only if the scope, decision and pending proposal are acceptable.
ssh-keygen -Y sign -f $key -n cai-approval $request
python -m cai_engine --home $runtimePath --approval-registry $registry approve $id --statement $request --signature "$request.sig"
python -m cai_engine --home $runtimePath verify
```

For denial use verdict DENY and optionally a printable ASCII reason (up to
256 characters) on approval-request. Sign those exact bytes and use deny
instead of approve. Never edit, reserialize or add a newline to a generated
statement; regenerate into a new file if necessary. The request file is
created exclusively. The signer must review the full record in a trusted
local process before signature; the verifier binds its SHA-384 digest to
the exact pending decision, not to a textual label.

The verifier accepts only Ed25519 SSHSIG v1, empty reserved field, namespace
cai-approval and SHA-512 message hashing. Statement lifetime is at most 300
seconds and cannot exceed pending expiry. Registry validity, revocation,
role, scope, runtime, verdict, decision, lifecycle/fact revision and
statement ID are checked. Successful approval and denial include the
statement, signature, derived principal, key digest and statement/signature
digests in evidence. Rejected attempts do not authorize. The completion
record is a local decision, never an actuator receipt.

## Recovery and explicit limits

An expired or revision-conflicting decision requires resubmission; a changed
registry requires stopping the old runtime, preserving evidence, withdrawing
the old registry and initializing a new runtime. Do not reset an existing
runtime to bypass refusal. If storage fails after approval is consumed but
before completion, preserve evidence and investigate; never retry blindly.
The local clock and process are trusted laboratory inputs. Privileged
rollback or rewriting of the entire local trust/evidence domain is not
prevented. The four existing expected failures remain visible. Incident
identity, verified assertions, signed trust manifest, hardware-backed
hybrid keys, external checkpoints and target-side enforcement are not
implemented by this correction.

See [change record](../../audits/CHG-CAI-ASSURANCE-006.md) and the
[proposed specification](../specifications/CAI-ENG-SEC-001-Core.md).
