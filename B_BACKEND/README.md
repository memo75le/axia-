# B — Backend et services

Le backend est organisé par domaines métier et capacités transversales. Les noms et le nombre définitifs des domaines seront extraits des sources AXIA, pas inventés ici.

## Principes
- API-first, contrats versionnés et documentation OpenAPI.
- Passerelle API, identité, autorisations, quotas et journalisation.
- Services métier séparés des adaptateurs fournisseurs.
- Traitement asynchrone pour les tâches longues.
- Idempotence, traçabilité, limites de débit et observabilité.
- Aucun secret, jeton ou donnée personnelle dans Git.

## Statut
Structure préparatoire. Les 7 000 chemins annoncés ne sont pas encore importés ni validés.
