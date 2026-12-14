//! Synthetic, in-memory exercise only. No CMS codec or authorization API.
#![forbid(unsafe_code)]

use aes_gcm::{AeadInPlace, Aes256Gcm, KeyInit};
use aes_kw::KekAes256;
use getrandom::SysRng;
use hkdf::Hkdf;
use ml_dsa::{Generate, Keypair, MlDsa87, Signature, SigningKey, VerifyingKey};
use ml_kem::{
    kem::{Decapsulate, KeyExport},
    ml_kem_1024::{Ciphertext, DecapsulationKey, EncapsulationKey},
};
use sha2::{Digest, Sha256, Sha384};
use std::num::NonZeroU64;
use zeroize::Zeroizing;

pub const MAX_BYTES: usize = 16 * 1024 * 1024;
const DOMAIN: &[u8] = b"cai-lab-primitive-check-v1";
// RFC 9629 section 5, RFC 9936 section 2.2.1. No NULL parameters, no ukm.
const OTHER_INFO: &[u8] = &[
    0x30, 0x10, 0x30, 0x0b, 0x06, 0x09, 0x60, 0x86, 0x48, 0x01, 0x65, 0x03, 0x04, 0x01, 0x2d, 0x02,
    0x01, 0x20,
];

/// Single public failure. No key material, plaintext, or provider diagnostics.
#[derive(Debug, Eq, PartialEq)]
pub struct Rejected;
type Result<T> = std::result::Result<T, Rejected>;

#[derive(Clone, Copy, Eq, PartialEq)]
pub struct Scope {
    deployment: &'static str,
    epoch: NonZeroU64,
}

impl Scope {
    /// Accept only exact case-sensitive pairs from the bundled design catalogue.
    pub fn new(sector: &str, deployment: &str, epoch: u64) -> Result<Self> {
        let epoch = NonZeroU64::new(epoch).ok_or(Rejected)?;
        let deployment = DEPLOYMENTS
            .iter()
            .find(|&&(s, d)| s == sector && d == deployment)
            .ok_or(Rejected)?
            .1;
        Ok(Self { deployment, epoch })
    }
}

pub struct Custodian(Scope, DecapsulationKey);
pub struct Recipient(Scope, EncapsulationKey);
pub struct Exporter(Scope, SigningKey<MlDsa87>);
pub struct PinnedVerifier(Scope, VerifyingKey<MlDsa87>);

/// No external deserialization. Only the exporter can construct a fixture.
pub struct Fixture {
    id: [u8; 16],
    encrypted: Encrypted,
    proof: Signature<MlDsa87>,
}

struct Encrypted {
    kem: Ciphertext,
    wrapped: [u8; 40],
    nonce: [u8; 12],
    content: Vec<u8>,
    tag: [u8; 16],
}

fn fresh<const N: usize>() -> Result<Zeroizing<[u8; N]>> {
    let mut buf = Zeroizing::new([0; N]);
    getrandom::fill(&mut *buf).map_err(|_| Rejected)?;
    Ok(buf)
}

fn wrapping_key(secret: &[u8]) -> Result<KekAes256> {
    let mut kek = Zeroizing::new([0u8; 32]);
    Hkdf::<Sha256>::new(None, secret)
        .expand(OTHER_INFO, &mut *kek)
        .map_err(|_| Rejected)?;
    KekAes256::try_from(kek.as_slice()).map_err(|_| Rejected)
}

fn check_len(n: usize) -> Result<()> {
    if (1..=MAX_BYTES).contains(&n) {
        Ok(())
    } else {
        Err(Rejected)
    }
}

impl Encrypted {
    fn encrypt(key: &EncapsulationKey, data: &[u8]) -> Result<Self> {
        check_len(data.len())?;
        // One uniformly random message per encapsulation, from a fallible OS RNG.
        let coins = fresh::<32>()?;
        let (kem, shared) = key.encapsulate_deterministic((&*coins).into());
        let shared = Zeroizing::new(shared);
        let cek = fresh::<32>()?;
        let nonce = *fresh::<12>()?;
        let mut wrapped = [0; 40];
        wrapping_key(&shared[..])?
            .wrap(&cek[..], &mut wrapped)
            .map_err(|_| Rejected)?;
        let mut buf = Zeroizing::new(data.to_vec());
        let tag = Aes256Gcm::new((&*cek).into())
            .encrypt_in_place_detached((&nonce).into(), b"", &mut buf)
            .map_err(|_| Rejected)?;
        Ok(Self {
            kem,
            wrapped,
            nonce,
            content: std::mem::take(&mut *buf),
            tag: tag.into(),
        })
    }

    // Private so callers cannot bypass the pinned signature check.
    fn decrypt(self, key: &DecapsulationKey) -> Result<Zeroizing<Vec<u8>>> {
        let shared = Zeroizing::new(key.decapsulate(&self.kem));
        let mut cek = Zeroizing::new([0u8; 32]);
        wrapping_key(&shared[..])?
            .unwrap(&self.wrapped, &mut *cek)
            .map_err(|_| Rejected)?;
        let mut buf = Zeroizing::new(self.content);
        Aes256Gcm::new((&*cek).into())
            .decrypt_in_place_detached((&self.nonce).into(), b"", &mut buf, (&self.tag).into())
            .map_err(|_| Rejected)?;
        Ok(buf)
    }

    // Pure ML-DSA signs this short fixture statement, not a prehash variant.
    // Fixed widths after the zero-terminated allowlisted ASCII deployment.
    fn statement(&self, scope: Scope, recipient: &EncapsulationKey, id: &[u8; 16]) -> Vec<u8> {
        let mut msg = Vec::with_capacity(2048);
        msg.extend_from_slice(scope.deployment.as_bytes());
        msg.push(0);
        msg.extend_from_slice(&scope.epoch.get().to_be_bytes());
        msg.extend_from_slice(id);
        msg.extend_from_slice(&Sha384::digest(recipient.to_bytes()));
        msg.extend_from_slice(&self.kem);
        msg.extend_from_slice(&self.wrapped);
        msg.extend_from_slice(&self.nonce);
        msg.extend_from_slice(&Sha384::digest(&self.content));
        msg.extend_from_slice(&self.tag);
        msg
    }
}

impl Exporter {
    pub fn generate(scope: Scope) -> Result<(Self, PinnedVerifier)> {
        let sk = SigningKey::<MlDsa87>::try_generate().map_err(|_| Rejected)?;
        let vk = sk.verifying_key();
        Ok((Self(scope, sk), PinnedVerifier(scope, vk)))
    }

    /// Caller must convey the returned ID and pinned keys via an independent trusted channel.
    pub fn seal(&self, to: &Recipient, data: &[u8]) -> Result<([u8; 16], Fixture)> {
        if self.0 != to.0 {
            return Err(Rejected);
        }
        let id = *fresh::<16>()?;
        let encrypted = Encrypted::encrypt(&to.1, data)?;
        let proof = self
            .1
            .expanded_key()
            .sign_randomized(
                &encrypted.statement(self.0, &to.1, &id),
                DOMAIN,
                &mut SysRng,
            )
            .map_err(|_| Rejected)?;
        Ok((
            id,
            Fixture {
                id,
                encrypted,
                proof,
            },
        ))
    }
}

impl Custodian {
    pub fn generate(scope: Scope) -> Result<(Self, Recipient)> {
        let key = DecapsulationKey::try_generate().map_err(|_| Rejected)?;
        let to = key.encapsulation_key().clone();
        Ok((Self(scope, key), Recipient(scope, to)))
    }

    /// Consumes one in-memory fixture. No persistent replay or rollback guarantee.
    pub fn open(
        &self,
        from: &PinnedVerifier,
        expected_id: [u8; 16],
        fixture: Fixture,
    ) -> Result<Zeroizing<Vec<u8>>> {
        check_len(fixture.encrypted.content.len())?;
        if self.0 != from.0 || expected_id != fixture.id {
            return Err(Rejected);
        }
        let msg = fixture
            .encrypted
            .statement(self.0, self.1.encapsulation_key(), &expected_id);
        if !from.1.verify_with_context(&msg, DOMAIN, &fixture.proof) {
            return Err(Rejected);
        }
        fixture.encrypted.decrypt(&self.1)
    }
}
const DEPLOYMENTS: [(&str, &str); 16] = [
    ("chemical", "lab-us-chem-01"),
    ("commercial_facilities", "lab-us-cf-01"),
    ("communications", "lab-us-comms-01"),
    ("critical_manufacturing", "lab-us-mfg-01"),
    ("dams", "lab-us-dam-01"),
    ("defense_industrial_base", "lab-us-dib-01"),
    ("emergency_services", "lab-us-es-01"),
    ("energy", "lab-us-en-01"),
    ("financial_services", "lab-us-fin-01"),
    ("food_agriculture", "lab-us-fa-01"),
    ("government_facilities", "lab-us-govf-01"),
    ("healthcare", "lab-us-hph-01"),
    ("information_technology", "lab-us-it-01"),
    ("nuclear", "lab-us-nuc-01"),
    ("transportation", "lab-us-trans-01"),
    ("water", "lab-us-water-01"),
];

#[cfg(test)]
mod tests;
