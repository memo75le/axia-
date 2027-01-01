# Code source partagé AXIA (`src/`)

Ce dossier contient la logique partagée entre le site vitrine, le catalogue et les registres.

| Fichier | Rôle |
|---|---|
| `app.js` | Point d'entrée du site (routage par hash, aucune persistance sensible) |
| `content.js` | Contenus éditoriaux de référence |
| `styles.css` | Feuille de style commune |
| `ecosystem.js` | Registre des 20 plateformes et de leurs pôles |
| `platforms.js` | Vue plateformes du catalogue |
| `business-entities.js` | Registre des 12 entités commerciales |
| `commerce-modules.js` | Modules commerce documentés |
| `payment-architecture.js` | Architecture de paiement documentée (aucune activation réelle) |
| `visual-identity.js` | Identité visuelle des 20 plateformes |
| `backend/` | Adaptateurs ou registres côté client |
| `security/` | Utilitaires de sécurité frontend |

## Règles

- Aucun secret ni donnée réelle de client dans ce dossier.
- Ne pas stocker de données financières ou d'identifiants sensibles dans le navigateur.
- Un module présent n'est pas une fonction opérationnelle.
