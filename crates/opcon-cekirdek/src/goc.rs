use std::fs;
use std::path::Path;
use crate::hata::Sonuc;

/// Eski `~/.evren` dizinini ve `evren.dpapi` anahtarini silmeden `~/.opcon` altina kopyalar.
pub fn eski_evren_goc_et(evren_kok: &Path, opcon_kok: &Path) -> Sonuc<bool> {
    if !evren_kok.exists() || opcon_kok.exists() {
        return Ok(false);
    }
    fs::create_dir_all(opcon_kok.join("kasa"))?;
    let eski_dpapi = evren_kok.join("evren.dpapi");
    if eski_dpapi.exists() {
        fs::copy(&eski_dpapi, opcon_kok.join("kasa").join("evren.kasa"))?;
    }
    for dosya in ["tercihler.json", "projeler.json", "window-state.json"] {
        let kaynak = evren_kok.join(dosya);
        if kaynak.exists() {
            fs::copy(&kaynak, opcon_kok.join(dosya))?;
        }
    }
    Ok(true)
}
