// AXIA SDK Rust — statut SCAFFOLD_ONLY, aucune opération réseau.
#[derive(Debug, Clone)]
pub struct Client {
    /// Endpoint réel [À FOURNIR]
    pub base_url: String,
}

#[derive(Debug)]
pub enum AxiaError {
    NotConfigured,
}

impl Client {
    /// Refuse de se construire sans configuration explicite.
    pub fn new(base_url: &str) -> Result<Self, AxiaError> {
        if base_url.is_empty() {
            return Err(AxiaError::NotConfigured);
        }
        Ok(Self { base_url: base_url.to_string() })
    }
}
