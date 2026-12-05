use thiserror::Error;

pub type Sonuc<T> = std::result::Result<T, OpconHata>;

#[derive(Debug, Error)]
pub enum OpconHata {
    #[error("Girdi/cikti hatasi: {0}")]
    Io(#[from] std::io::Error),

    #[error("JSON hatasi: {0}")]
    Json(#[from] serde_json::Error),

    #[error("Kasa sifreleme/cozme hatasi: {0}")]
    Kasa(String),

    #[error("Saglayici izinli degil: {0}")]
    SaglayiciYasak(String),

    #[error("Saglayici bulunamadi: {0}")]
    SaglayiciYok(String),

    #[error("Gecersiz yapilandirma: {0}")]
    Gecersiz(String),
}
