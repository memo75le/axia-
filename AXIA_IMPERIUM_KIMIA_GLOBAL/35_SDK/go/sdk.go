// AXIA SDK Go — statut SCAFFOLD_ONLY, aucune opération réseau.
package axia

import "errors"

// ErrNotConfigured est retournée tant que l'endpoint et les contrats [À FOURNIR] ne sont pas définis.
var ErrNotConfigured = errors.New("AXIA: [À FOURNIR]")

// Client représente un client SDK minimal ; aucune URL ni clé par défaut.
type Client struct {
	BaseURL string // [À FOURNIR]
}

// NewClient refuse de se construire sans configuration explicite.
func NewClient(baseURL string) (*Client, error) {
	if baseURL == "" {
		return nil, ErrNotConfigured
	}
	return &Client{BaseURL: baseURL}, nil
}
