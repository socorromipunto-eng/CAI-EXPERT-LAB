# Security policy

## Project status and supported use

CAI-EXPERT-LAB is a research/reference project, not a production security
boundary or a supported operational security product. The repository license
limits use; operational, production, or commercial use requires prior written
authorization as stated in `LICENSE.md`. No service-level commitment or
response-time guarantee is made by this policy.

## Reporting a vulnerability

Please do not publish exploitable vulnerability details in a public issue,
pull request, discussion, or commit.

1. If GitHub's **Report a vulnerability** option is available on this
   repository, use it to create a private security advisory and include the
   affected commit, component, impact, and minimal reproduction steps.
2. If that private reporting option is unavailable, contact the repository
   owner through the contact method listed on the owner's GitHub profile.
   Do not send secrets, personal data, or operational environment data that
   are not necessary to reproduce the issue.
3. The maintainer will acknowledge and triage reports when available, coordinate
   any disclosure with the reporter, and document the disposition. This project
   does not promise a response or remediation deadline.

The repository owner must enable and periodically verify GitHub private
vulnerability reporting and maintain a monitored contact route. The presence
of this file alone does not prove that either route is enabled or monitored.

## Scope and handling

Reports should concern security defects in code or repository-controlled
configuration. Please distinguish a confirmed defect from a limitation already
documented in the project. Do not test against systems or environments that
you do not own or have explicit permission to assess.

## USA sector laboratory

[Sector diagrams and review cases](labs/ai/sector-mcp/SECTORS.md) · [Architecture](labs/ai/sector-mcp/README.md) · [Rust laboratory](labs/ai/sector-mcp/crypto/README.md) · [Governance](AI-GOVERNANCE.md) · [License](LICENSE.md) · [Confidentiality](legal/CAI-Confidentiality-and-Disclosure-Rules.md)

This policy covers the 16 profiles, proposed MCP interfaces, Rust examples, cryptography tests, fixtures, diagrams and verification scripts. Antonio José Socorro Marín is the project owner. Each profile identifies review roles for that exercise. Those roles confer no access to a live service.

### Data handling

Use invented identifiers and synthetic values throughout the exercise. Each sector profile lists excluded material. Do not copy real records into fixtures, prompts, screenshots, CI logs, issue reports or commit messages. Never reuse a Git signing key as a laboratory key. Keep signing credentials, private keys and recovery material outside the repository.

If sensitive material appears, stop sharing the artifact. Record the affected revision and location without reproducing the material. Use the private reporting route above. The responsible owner should restrict access, assess exposure and arrange credential rotation when appropriate. A corrected file alone cannot establish that earlier copies are contained.

### Review boundaries

| Component | Permitted review | Stop and report privately |
|---|---|---|
| Sector profile and diagram | Compare the stated reviewer, excluded data and decision boundary with the proposed contract | A diagram assigns operational authority or exposes real data |
| MCP design | Trace synthetic records through the proposed namespace and review queue | An example requires live access, crosses sector scope or treats an approval label as identity |
| Rust calculations and cryptography | Compare synthetic observations, altered-input rejections and expected results | A changed input receives an unexpected trusted result or secrets appear in output |
| Evidence and CI | Check the exact revision, manifests and test results | The record claims a missing test ran, hides an exception or publishes sensitive logs |

### Minimum private report

Include the commit SHA, sector ID, requirement or test ID, component path, expected result, observed result and a minimal synthetic example. State whether the observation came from documentation, a local run or CI. Keep unresolved failures visible when recording recovery.

The diagrams describe design intent. A verified Git signature identifies a signed revision. It does not authenticate an operational approver. Local checksums cannot independently prove log completeness. The Rust examples do not deploy MCP servers or establish key custody, service isolation, external anchoring or regulatory compliance. Deployment remains on HOLD.

## Repository tooling and document export

See the [tool catalogue](tools/README.md) and [actual interface register](CAI-Engine/implementation/TOOL-INTERFACES.md).
Run document compilation, mutation checks and demos in an isolated checkout
using reviewed dependencies. Never include untracked customer material,
private keys, live incident records or credentials in a compilation. The
review builder uses tracked Markdown and local repository diagrams; review
its content and recorded source hashes before any disclosure. A Word review
edition is not a filed or approved deposit. Retain prior output directories;
do not use packaging as a cleanup operation. Use a dedicated disposable
runtime for demonstrations; an initialized reference MCP server may write
local state during startup or tool calls. No tool in this register expands
the owner's authority or establishes a production security boundary.

## Signed reference approvals (CHG-CAI-ASSURANCE-006)

The [lab procedure](CAI-Engine/implementation/APPROVAL-LAB.md) uses a separate
Ed25519 approval key, a pinned fixture registry, scoped short-lived statements
and an in-process signature verifier. A label alone cannot complete a pending
decision. Do not reuse Git signing keys or commit private keys. A registry
controlled by the same host is not an independent trust authority. Protect
and provision it outside the governed client; treat changes, expiry and
revocation as stop/reprovision events. No external authority, live key rotation,
human presence proof, PQ approval signature or enforcement against hostile
local code is claimed. Retain rejected and accepted events privately.
Production and external actuation remain HOLD.
