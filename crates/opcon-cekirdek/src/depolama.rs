use std::fs::{self, OpenOptions};
use std::io::Write;
use std::path::Path;
use std::sync::atomic::{AtomicU64, Ordering};
use std::thread;
use std::time::{Duration, SystemTime, UNIX_EPOCH};
use serde::de::DeserializeOwned;
use serde::Serialize;
use crate::hata::Sonuc;

static SIRA: AtomicU64 = AtomicU64::new(1);

fn simdi_ms() -> u128 {
    SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map(|d| d.as_millis())
        .unwrap_or(0)
}

pub fn atomik_yaz_json<T: Serialize>(yol: &Path, veri: &T) -> Sonuc<()> {
    if let Some(ebeveyn) = yol.parent() {
        fs::create_dir_all(ebeveyn)?;
    }
    let pid = std::process::id();
    let seq = SIRA.fetch_add(1, Ordering::Relaxed);
    let gecici = yol.with_extension(format!("{pid}.{seq}.tmp"));
    let bayt = serde_json::to_vec_pretty(veri)?;
    {
        let mut f = OpenOptions::new().create(true).write(true).truncate(true).open(&gecici)?;
        f.write_all(&bayt)?;
        f.sync_all()?;
    }

    let gecikmeler = [50u64, 100, 150, 200];
    let mut son_hata = None;
    for (i, &bekle) in std::iter::once(&0u64).chain(gecikmeler.iter()).enumerate() {
        if bekle > 0 {
            thread::sleep(Duration::from_millis(bekle));
        }
        match fs::rename(&gecici, yol) {
            Ok(()) => return Ok(()),
            Err(e) if i < gecikmeler.len() => {
                son_hata = Some(e);
            }
            Err(e) => {
                let _ = fs::remove_file(&gecici);
                return Err(e.into());
            }
        }
    }
    let _ = fs::remove_file(&gecici);
    Err(son_hata.unwrap_or_else(|| std::io::Error::other("rename failed")).into())
}

pub fn guvenli_oku_json<T: DeserializeOwned + Default>(yol: &Path) -> Sonuc<T> {
    if !yol.exists() {
        return Ok(T::default());
    }
    let bayt = fs::read(yol)?;
    match serde_json::from_slice::<T>(&bayt) {
        Ok(v) => Ok(v),
        Err(_) => {
            let yedek = yol.with_extension(format!("corrupt-{}.bak", simdi_ms()));
            let _ = fs::copy(yol, yedek);
            Ok(T::default())
        }
    }
}
