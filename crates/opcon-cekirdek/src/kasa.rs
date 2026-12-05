use std::fmt;
use std::fs;
use std::path::{Path, PathBuf};
use crate::hata::{OpconHata, Sonuc};

/// Bellek icinde temizlenen ve Debug ciktisinda asla gorunmeyen gizli anahtar.
#[derive(Clone, PartialEq, Eq)]
pub struct GizliAnahtar(String);

impl GizliAnahtar {
    pub fn yeni(deger: impl Into<String>) -> Self {
        Self(deger.into())
    }

    pub fn deger(&self) -> &str {
        &self.0
    }
}

impl fmt::Debug for GizliAnahtar {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str("[REDACTED]")
    }
}

impl Drop for GizliAnahtar {
    fn drop(&mut self) {
        let bytes = unsafe { self.0.as_bytes_mut() };
        for b in bytes.iter_mut() {
            unsafe { std::ptr::write_volatile(b, 0) };
        }
    }
}

pub struct AnahtarKasasi {
    kasa_dizini: PathBuf,
}

impl AnahtarKasasi {
    pub fn yeni(kasa_dizini: PathBuf) -> Self {
        Self { kasa_dizini }
    }

    fn dosya_yolu(&self, saglayici_id: &str) -> PathBuf {
        let temiz: String = saglayici_id
            .chars()
            .filter(|c| c.is_ascii_alphanumeric() || *c == '-' || *c == '_')
            .collect();
        self.kasa_dizini.join(format!("{temiz}.kasa"))
    }

    pub fn kaydet(&self, saglayici_id: &str, anahtar: &GizliAnahtar) -> Sonuc<()> {
        fs::create_dir_all(&self.kasa_dizini)?;
        let sifreli = koru_bayt(anahtar.deger().as_bytes())?;
        fs::write(self.dosya_yolu(saglayici_id), sifreli)?;
        Ok(())
    }

    pub fn oku(&self, saglayici_id: &str) -> Sonuc<Option<GizliAnahtar>> {
        let yol = self.dosya_yolu(saglayici_id);
        if !yol.exists() {
            return Ok(None);
        }
        let sifreli = fs::read(&yol)?;
        let acik = coz_bayt(&sifreli)?;
        let metin = String::from_utf8(acik).map_err(|e| OpconHata::Kasa(e.to_string()))?;
        Ok(Some(GizliAnahtar::yeni(metin)))
    }

    pub fn sil(&self, saglayici_id: &str) -> Sonuc<()> {
        let yol = self.dosya_yolu(saglayici_id);
        if yol.exists() {
            fs::remove_file(yol)?;
        }
        Ok(())
    }

    pub fn kayitli_mi(&self, saglayici_id: &str) -> bool {
        self.dosya_yolu(saglayici_id).exists()
    }

    pub fn yol(&self) -> &Path {
        &self.kasa_dizini
    }
}

#[cfg(windows)]
fn koru_bayt(ham: &[u8]) -> Sonuc<Vec<u8>> {
    use windows_sys::Win32::Security::Cryptography::{
        CryptProtectData, CRYPTPROTECT_UI_FORBIDDEN, CRYPT_INTEGER_BLOB,
    };
    use windows_sys::Win32::System::Memory::LocalFree;

    let mut girdi = CRYPT_INTEGER_BLOB {
        cbData: ham.len() as u32,
        pbData: ham.as_ptr() as *mut u8,
    };
    let mut cikti = CRYPT_INTEGER_BLOB {
        cbData: 0,
        pbData: std::ptr::null_mut(),
    };
    let ok = unsafe {
        CryptProtectData(
            &mut girdi,
            std::ptr::null(),
            std::ptr::null(),
            std::ptr::null_mut(),
            std::ptr::null(),
            CRYPTPROTECT_UI_FORBIDDEN,
            &mut cikti,
        )
    };
    if ok == 0 {
        return Err(OpconHata::Kasa(std::io::Error::last_os_error().to_string()));
    }
    let dilim = unsafe { std::slice::from_raw_parts(cikti.pbData, cikti.cbData as usize) }.to_vec();
    unsafe { LocalFree(cikti.pbData as *mut _) };
    Ok(dilim)
}

#[cfg(windows)]
fn coz_bayt(sifreli: &[u8]) -> Sonuc<Vec<u8>> {
    use windows_sys::Win32::Security::Cryptography::{
        CryptUnprotectData, CRYPTPROTECT_UI_FORBIDDEN, CRYPT_INTEGER_BLOB,
    };
    use windows_sys::Win32::System::Memory::LocalFree;

    let mut girdi = CRYPT_INTEGER_BLOB {
        cbData: sifreli.len() as u32,
        pbData: sifreli.as_ptr() as *mut u8,
    };
    let mut cikti = CRYPT_INTEGER_BLOB {
        cbData: 0,
        pbData: std::ptr::null_mut(),
    };
    let ok = unsafe {
        CryptUnprotectData(
            &mut girdi,
            std::ptr::null_mut(),
            std::ptr::null(),
            std::ptr::null_mut(),
            std::ptr::null(),
            CRYPTPROTECT_UI_FORBIDDEN,
            &mut cikti,
        )
    };
    if ok == 0 {
        return Err(OpconHata::Kasa(std::io::Error::last_os_error().to_string()));
    }
    let dilim = unsafe { std::slice::from_raw_parts(cikti.pbData, cikti.cbData as usize) }.to_vec();
    unsafe { LocalFree(cikti.pbData as *mut _) };
    Ok(dilim)
}

#[cfg(not(windows))]
fn koru_bayt(ham: &[u8]) -> Sonuc<Vec<u8>> {
    // Non-Windows fallback (macOS Keychain integration added in opcon-05; XOR obfuscation only for unit tests).
    Ok(ham.iter().map(|b| b ^ 0x5A).collect())
}

#[cfg(not(windows))]
fn coz_bayt(sifreli: &[u8]) -> Sonuc<Vec<u8>> {
    Ok(sifreli.iter().map(|b| b ^ 0x5A).collect())
}
