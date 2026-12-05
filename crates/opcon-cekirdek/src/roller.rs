use serde::{Deserialize, Deserializer, Serialize};

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum Rol {
    Operator,
    Chief,
    Architect,
    Audit,
}

impl Default for Rol {
    fn default() -> Self {
        Rol::Operator
    }
}

impl<'de> Deserialize<'de> for Rol {
    fn deserialize<D: Deserializer<'de>>(d: D) -> Result<Self, D::Error> {
        let s = String::deserialize(d)?.to_ascii_lowercase();
        Ok(match s.as_str() {
            "chief" | "sef" | "orkestrator" => Rol::Chief,
            "architect" | "mimar" => Rol::Architect,
            "audit" | "denetci" => Rol::Audit,
            _ => Rol::Operator,
        })
    }
}

#[derive(Debug, Clone, Serialize)]
pub struct RolPolitika {
    pub rol: Rol,
    pub rozet: Option<&'static str>,
    pub varsayilan_duzenleme_kapali: bool,
    pub kesin_salt_okunur: bool,
    pub engelli_araclar: &'static [&'static str],
}

impl Rol {
    pub fn politika(self) -> RolPolitika {
        match self {
            Rol::Operator => RolPolitika {
                rol: self,
                rozet: None,
                varsayilan_duzenleme_kapali: false,
                kesin_salt_okunur: false,
                engelli_araclar: &[],
            },
            Rol::Chief => RolPolitika {
                rol: self,
                rozet: Some("CHIEF"),
                varsayilan_duzenleme_kapali: true,
                kesin_salt_okunur: false,
                engelli_araclar: &["Edit", "Write", "NotebookEdit"],
            },
            Rol::Architect => RolPolitika {
                rol: self,
                rozet: Some("ARCH"),
                varsayilan_duzenleme_kapali: true,
                kesin_salt_okunur: false,
                engelli_araclar: &["Edit", "Write", "NotebookEdit"],
            },
            Rol::Audit => RolPolitika {
                rol: self,
                rozet: Some("AUDIT"),
                varsayilan_duzenleme_kapali: true,
                kesin_salt_okunur: true,
                engelli_araclar: &["Edit", "Write", "NotebookEdit", "Bash"],
            },
        }
    }
}
