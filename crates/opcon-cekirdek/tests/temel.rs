use opcon_cekirdek::{depolama, goc, kasa, roller, saglayici, OpconHata};
use serde::{Deserialize, Serialize};

#[derive(Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
struct Ornek {
    sayac: u32,
}

#[test]
fn atomik_depolama_ve_bozuk_yedekleme() {
    let gecici = tempfile::tempdir().unwrap();
    let f = gecici.path().join("ayar.json");
    depolama::atomik_yaz_json(&f, &Ornek { sayac: 42 }).unwrap();
    let okunan: Ornek = depolama::guvenli_oku_json(&f).unwrap();
    assert_eq!(okunan.sayac, 42);

    std::fs::write(&f, b"{bozuk json").unwrap();
    let kurtarilan: Ornek = depolama::guvenli_oku_json(&f).unwrap();
    assert_eq!(kurtarilan.sayac, 0);
    let bak_var = std::fs::read_dir(gecici.path())
        .unwrap()
        .filter_map(|e| e.ok())
        .any(|e| e.file_name().to_string_lossy().contains(".corrupt-"));
    assert!(bak_var);
}

#[test]
fn saglayicilar_ve_kurumsal_kilit() {
    let mut ayar = saglayici::SaglayiciAyarlari::varsayilan();
    assert_eq!(ayar.saglayicilar.len(), 8);
    assert!(ayar.saglayici_sec("evren").is_ok());
    ayar.izinli_saglayicilar = Some(vec!["evren".into(), "ollama".into()]);
    assert!(matches!(ayar.saglayici_sec("openai"), Err(OpconHata::SaglayiciYasak(_))));
    assert!(ayar.saglayici_sec("ollama").is_ok());
}

#[test]
fn roller_eski_adlarla_geri_uyumlu() {
    let r1: roller::Rol = serde_json::from_str(""orkestrator"").unwrap();
    let r2: roller::Rol = serde_json::from_str(""sef"").unwrap();
    let r3: roller::Rol = serde_json::from_str(""audit"").unwrap();
    assert_eq!(r1, roller::Rol::Chief);
    assert_eq!(r2, roller::Rol::Chief);
    assert_eq!(r3, roller::Rol::Audit);
    assert!(r3.politika().kesin_salt_okunur);
    assert!(roller::Rol::Operator.politika().rozet.is_none());
}

#[test]
fn kasa_duz_metin_sizdirmaz_ve_debug_gizler() {
    let gecici = tempfile::tempdir().unwrap();
    let k = kasa::AnahtarKasasi::yeni(gecici.path().join("kasa"));
    let gizli = kasa::GizliAnahtar::yeni("sk-opcon-super-gizli-999");
    assert_eq!(format!("{gizli:?}"), "[REDACTED]");
    k.kaydet("evren", &gizli).unwrap();
    let ham = std::fs::read(gecici.path().join("kasa").join("evren.kasa")).unwrap();
    assert!(!ham.windows(10).any(|w| w == b"super-gizl"));
    let okunan = k.oku("evren").unwrap().unwrap();
    assert_eq!(okunan.deger(), "sk-opcon-super-gizli-999");
}

#[test]
fn evren_dizininden_bozmayan_goc() {
    let gecici = tempfile::tempdir().unwrap();
    let evren = gecici.path().join(".evren");
    let opcon = gecici.path().join(".opcon");
    std::fs::create_dir_all(&evren).unwrap();
    std::fs::write(evren.join("evren.dpapi"), b"DPAPI_BLOB").unwrap();
    assert!(goc::eski_evren_goc_et(&evren, &opcon).unwrap());
    assert!(evren.join("evren.dpapi").exists());
    assert!(opcon.join("kasa").join("evren.kasa").exists());
}
