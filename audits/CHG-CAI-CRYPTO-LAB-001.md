# CHG-CAI-CRYPTO-LAB-001 | Synthetic Rust cryptography tests

**Decision — HOLD.** Candidate for an owner-signed review branch only. Base revision 9428e9e44b74d1f91f18adf413b857462b957917. This additive laboratory change accompanies [the sector review](CHG-CAI-USA16-MCP-PQC-001.md). Owner Antonio José Socorro Marín requested implementation and publication for review. The enclosing signed commit, once published, is the Git reference. Governance approval, technical acceptance and release remain separate.

## Scope

The [design and test procedure](../labs/ai/sector-mcp/crypto/README.md) precede the Rust implementation. AI assistance covered design interpretation, dependency selection, code, tests and documentation. The six new paths listed below had no base blobs. No change to CORE, USA enforcement, EU, Python engine, approved namespaces, legal policy, GitHub settings or deployment. No network services, credentials, private keys or real data are included. Cargo.lock pins the builder's dependency graph. The provider is experimental and requires independent review.

## Builder evidence

Linux, rustc and cargo 1.100.1. Cargo formatting passed. Both locked offline test profiles reported 11 passed, 0 failed, 0 ignored. This is one suite in two profiles. The suite exercised the following cases.

| Control | Evidence | Remaining uncertainty |
|---|---|---|
| Deployment isolation | 16 synthetic round trips and 240 conflicting pairs, changed epoch, missing epoch, look-alike identifiers | The application must independently authenticate the catalogue and isolate accounts |
| Key separation | Swapped signer, recipient, object ID, context and proof rejected | No revocation or protected custody |
| Authenticated recovery | Altered KEM, wrapped CEK, nonce, payload, tag and truncation rejected at both the signature and private recovery layers | No CMS parser, persistent replay database, witness or independent recovery qualification |
| Size and freshness | Empty and oversize rejected, 1 byte and 16 MiB accepted. Two sealings sampled for distinct outputs | No RNG fault injection or entropy health assurance |
| Provider checks | AES-256-GCM fixed vector and HKDF plus AES-wrap value derived separately with Python hmac and cryptography | No validation of the complete algorithm suite |

In an additional disposable builder check, OpenSSL 3.5.10 verified the Rust ML-DSA-87 signature using the lab context. OpenSSL decapsulated a Rust ML-KEM-1024 encapsulation to its synthetic public key and the SHA-384 hashes of the two secrets agreed. This was a single interoperability sample outside the 11 committed tests. No secret or disposable harness was included.

## Adverse review and rollback

A compromised caller can supply an untrusted verifier if the host fails to pin it. The fixture permits no parsing of external archives and offers no authorization verdict. The tested processes share memory. Secret buffers use best-effort zeroization and provider features, which do not guarantee erasure of stack copies, expanded schedules or crash dumps. The caller must hold authenticated policy, trusted time and durable anti-replay state. No Windows, independent technical, supply-chain or governance clearance is claimed. Block deployment, key import, official statement signing and archive recovery. To withdraw before integration, decline the branch. After integration use a reviewed owner-signed revert, repeat regression checks and retain the audit record.

## Candidate SHA-256 by path

Paths are relative to labs/ai/sector-mcp/crypto.

~~~text
306fd52e74fca6746e12acc750f232de15e71da917756a1270d74c91f5eb7368  .gitignore
5d0be78eb6c8171d94260ec626a1959f261d7accfce76c3e30c501d441b6b330  Cargo.lock
e51c204648aa7e5a3d162ef0ac768872c5bc2a8713f5a597d172e70725c18835  Cargo.toml
d301a93c1ebfb28af26495750fb6d9f999e11572eae2d905dd21ce6b49fc879c  README.md
4866e39fa6e96eb8ce1dedddd1b443b25f7339766b89c227bb84c83d28209307  src/lib.rs
bf29c4b3d1a520e20fb0a8cd5a814be5fe01ae2ed485bfbf61b66c9dc7c2b02b  src/tests.rs
~~~
