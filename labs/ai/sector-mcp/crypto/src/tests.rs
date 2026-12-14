use super::*;

fn scope() -> Scope {
    Scope::new("water", "lab-us-water-01", 1).unwrap()
}
const DATA: &[u8] = b"synthetic fixture\x00\xff";

#[test]
fn every_deployment_round_trip() {
    for (s, d) in DEPLOYMENTS {
        let scope = Scope::new(s, d, 1).unwrap();
        let (sk, vk) = Exporter::generate(scope).unwrap();
        let (dk, ek) = Custodian::generate(scope).unwrap();
        let (id, sealed) = sk.seal(&ek, DATA).unwrap();
        assert_eq!(sealed.proof.encode().len(), 4627);
        assert_eq!(sealed.encrypted.kem.len(), 1568);
        assert_eq!(&**dk.open(&vk, id, sealed).unwrap(), DATA);
    }
}
#[test]
fn reject_foreign_deployments_and_unknown_values() {
    let mut denied = 0;
    for (s, d) in DEPLOYMENTS {
        assert!(Scope::new(s, d, 0).is_err());
        for (other, _) in DEPLOYMENTS {
            if other != s {
                assert!(Scope::new(other, d, 1).is_err());
                denied += 1;
            }
        }
    }
    assert_eq!(denied, 240);
    assert!(Scope::new("water", "lab-us-water-01 ", 1).is_err());
    assert!(Scope::new("Water", "lab-us-water-01", 1).is_err());
}

#[test]
fn cross_sector_and_epoch_denied() {
    let (sk, vk) = Exporter::generate(scope()).unwrap();
    let (_, ek) = Custodian::generate(scope()).unwrap();
    for scope in [
        Scope::new("water", "lab-us-water-01", 2).unwrap(),
        Scope::new("energy", "lab-us-en-01", 1).unwrap(),
    ] {
        let (other, foreign) = Custodian::generate(scope).unwrap();
        assert!(sk.seal(&foreign, DATA).is_err());
        let (id, f) = sk.seal(&ek, DATA).unwrap();
        assert!(other.open(&vk, id, f).is_err());
    }
}

#[test]
fn wrong_signer_recipient_and_id() {
    let (sk, vk) = Exporter::generate(scope()).unwrap();
    let (_, attacker) = Exporter::generate(scope()).unwrap();
    let (dk, ek) = Custodian::generate(scope()).unwrap();
    let (other, _) = Custodian::generate(scope()).unwrap();
    let (id, f) = sk.seal(&ek, DATA).unwrap();
    assert!(dk.open(&attacker, id, f).is_err());
    let (id, f) = sk.seal(&ek, DATA).unwrap();
    assert!(other.open(&vk, id, f).is_err());
    let (mut id, f) = sk.seal(&ek, DATA).unwrap();
    id[0] ^= 1;
    assert!(dk.open(&vk, id, f).is_err());
}

fn corrupt(e: &mut Encrypted, i: usize) {
    match i {
        0 => e.kem[0] ^= 1,
        1 => e.wrapped[3] ^= 1,
        2 => e.nonce[4] ^= 1,
        3 => e.content[0] ^= 1,
        4 => e.tag[1] ^= 1,
        5 => {
            e.content.pop();
        }
        _ => unreachable!(),
    }
}

#[test]
fn reject_each_corruption_even_without_outer_proof() {
    let (dk, ek) = Custodian::generate(scope()).unwrap();
    for i in 0..6 {
        let mut e = Encrypted::encrypt(&ek.1, DATA).unwrap();
        corrupt(&mut e, i);
        assert!(e.decrypt(&dk.1).is_err());
    }
}

#[test]
fn signature_covers_each_encrypted_field() {
    let (sk, vk) = Exporter::generate(scope()).unwrap();
    let (dk, ek) = Custodian::generate(scope()).unwrap();
    for i in 0..6 {
        let (id, mut f) = sk.seal(&ek, DATA).unwrap();
        corrupt(&mut f.encrypted, i);
        let m = f.encrypted.statement(scope(), &ek.1, &id);
        assert!(!vk.1.verify_with_context(&m, DOMAIN, &f.proof));
        assert!(dk.open(&vk, id, f).is_err());
    }
}

#[test]
fn wrong_context_and_swapped_proof() {
    let (sk, vk) = Exporter::generate(scope()).unwrap();
    let (dk, ek) = Custodian::generate(scope()).unwrap();
    let (id, mut f) = sk.seal(&ek, DATA).unwrap();
    let (_, other) = sk.seal(&ek, DATA).unwrap();
    let m = f.encrypted.statement(scope(), &ek.1, &id);
    assert!(!vk
        .1
        .verify_with_context(&m, b"cai-archive-receipt", &f.proof));
    f.proof = other.proof;
    assert!(dk.open(&vk, id, f).is_err());
}

#[test]
fn fresh_material() {
    let (sk, _) = Exporter::generate(scope()).unwrap();
    let (_, ek) = Custodian::generate(scope()).unwrap();
    let (a, f) = sk.seal(&ek, DATA).unwrap();
    let (b, g) = sk.seal(&ek, DATA).unwrap();
    assert_ne!(a, b);
    assert!(f.encrypted.kem != g.encrypted.kem);
    assert!(f.encrypted.wrapped != g.encrypted.wrapped);
    assert!(f.encrypted.nonce != g.encrypted.nonce);
    assert!(f.encrypted.content != g.encrypted.content);
}
#[test]
fn size_boundaries() {
    let (sk, vk) = Exporter::generate(scope()).unwrap();
    let (dk, ek) = Custodian::generate(scope()).unwrap();
    let data = vec![7; MAX_BYTES + 1];
    assert!(sk.seal(&ek, b"").is_err());
    assert!(sk.seal(&ek, &data).is_err());
    for n in [1, MAX_BYTES] {
        let (id, f) = sk.seal(&ek, &data[..n]).unwrap();
        assert!(*dk.open(&vk, id, f).unwrap() == data[..n]);
    }
}
#[test]
fn aes_gcm_256_zero_vector() {
    let mut data = [0u8; 16];
    let tag = Aes256Gcm::new((&[0u8; 32]).into())
        .encrypt_in_place_detached((&[0u8; 12]).into(), b"", &mut data)
        .unwrap();
    assert_eq!(data, 0xcea7403d4d606b6e074ec5d3baf39d18u128.to_be_bytes());
    assert_eq!(
        tag[..],
        0xd0d1c8a799996bf0265b98b5d48ab919u128.to_be_bytes()
    );
}

#[test]
fn hkdf_and_wrap_cross_provider_vector() {
    // Independent synthetic fixture from Python hmac + cryptography keywrap.
    let data: [u8; 32] = std::array::from_fn(|n| u8::try_from(n).unwrap());
    let mut wrapped = [0; 40];
    wrapping_key(&data)
        .unwrap()
        .wrap(&data, &mut wrapped)
        .unwrap();
    assert_eq!(
        wrapped,
        [
            35, 52, 162, 96, 17, 94, 31, 67, 196, 250, 35, 123, 82, 64, 201, 236, 184, 127, 178,
            99, 72, 43, 208, 100, 119, 243, 189, 204, 194, 215, 143, 130, 219, 60, 38, 181, 125,
            174, 36, 44
        ]
    );
}
