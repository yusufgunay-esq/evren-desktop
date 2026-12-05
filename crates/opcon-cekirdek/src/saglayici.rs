use serde::{Deserialize, Serialize};
use crate::hata::{OpconHata, Sonuc};

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum SaglayiciProtokol {
    Anthropic,
    OpenAi,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct SaglayiciTanim {
    pub id: String,
    pub kod: String,
    pub ad: String,
    pub protokol: SaglayiciProtokol,
    pub taban_url: String,
    pub anahtar_gerekli: bool,
    pub cli_giris_modu: bool,
    pub varsayilan_model: String,
}

#[derive(Debug, Clone, Default, Serialize, Deserialize)]
pub struct SaglayiciAyarlari {
    pub saglayicilar: Vec<SaglayiciTanim>,
    pub izinli_saglayicilar: Option<Vec<String>>,
    pub etkin_saglayici: Option<String>,
}

pub fn yerlesik_saglayicilar() -> Vec<SaglayiciTanim> {
    vec![
        SaglayiciTanim {
            id: "evren".into(),
            kod: "EVR".into(),
            ad: "EVREN".into(),
            protokol: SaglayiciProtokol::Anthropic,
            taban_url: "https://evren-llmapi.ssyz.org.tr".into(),
            anahtar_gerekli: true,
            cli_giris_modu: false,
            varsayilan_model: "deepseek-v4.1-flash".into(),
        },
        SaglayiciTanim {
            id: "claude".into(),
            kod: "CLD".into(),
            ad: "Claude (Anthropic / CLI)".into(),
            protokol: SaglayiciProtokol::Anthropic,
            taban_url: String::new(),
            anahtar_gerekli: false,
            cli_giris_modu: true,
            varsayilan_model: "claude-sonnet-4-5".into(),
        },
        SaglayiciTanim {
            id: "deepseek".into(),
            kod: "DSK".into(),
            ad: "DeepSeek".into(),
            protokol: SaglayiciProtokol::Anthropic,
            taban_url: "https://api.deepseek.com/anthropic".into(),
            anahtar_gerekli: true,
            cli_giris_modu: false,
            varsayilan_model: "deepseek-chat".into(),
        },
        SaglayiciTanim {
            id: "openrouter".into(),
            kod: "OPR".into(),
            ad: "OpenRouter".into(),
            protokol: SaglayiciProtokol::Anthropic,
            taban_url: "https://openrouter.ai/api".into(),
            anahtar_gerekli: true,
            cli_giris_modu: false,
            varsayilan_model: "anthropic/claude-sonnet-4".into(),
        },
        SaglayiciTanim {
            id: "nvidia".into(),
            kod: "NVD".into(),
            ad: "NVIDIA NIM".into(),
            protokol: SaglayiciProtokol::OpenAi,
            taban_url: "https://integrate.api.nvidia.com/v1".into(),
            anahtar_gerekli: true,
            cli_giris_modu: false,
            varsayilan_model: "qwen/qwen3-coder-480b-a35b-instruct".into(),
        },
        SaglayiciTanim {
            id: "openai".into(),
            kod: "OAI".into(),
            ad: "OpenAI".into(),
            protokol: SaglayiciProtokol::OpenAi,
            taban_url: "https://api.openai.com/v1".into(),
            anahtar_gerekli: true,
            cli_giris_modu: false,
            varsayilan_model: "gpt-4.1".into(),
        },
        SaglayiciTanim {
            id: "ollama".into(),
            kod: "LOC".into(),
            ad: "Ollama (Yerel)".into(),
            protokol: SaglayiciProtokol::Anthropic,
            taban_url: "http://127.0.0.1:11434".into(),
            anahtar_gerekli: false,
            cli_giris_modu: false,
            varsayilan_model: "qwen2.5-coder:32b".into(),
        },
        SaglayiciTanim {
            id: "custom".into(),
            kod: "API".into(),
            ad: "Ozel Ucnokta".into(),
            protokol: SaglayiciProtokol::OpenAi,
            taban_url: String::new(),
            anahtar_gerekli: true,
            cli_giris_modu: false,
            varsayilan_model: String::new(),
        },
    ]
}

impl SaglayiciAyarlari {
    pub fn varsayilan() -> Self {
        Self {
            saglayicilar: yerlesik_saglayicilar(),
            izinli_saglayicilar: None,
            etkin_saglayici: Some("evren".into()),
        }
    }

    pub fn saglayici_sec(&self, id: &str) -> Sonuc<&SaglayiciTanim> {
        if let Some(ref izinli) = self.izinli_saglayicilar {
            if !izinli.is_empty() && !izinli.iter().any(|x| x == id) {
                return Err(OpconHata::SaglayiciYasak(id.to_string()));
            }
        }
        self.saglayicilar
            .iter()
            .find(|s| s.id == id)
            .ok_or_else(|| OpconHata::SaglayiciYok(id.to_string()))
    }
}
