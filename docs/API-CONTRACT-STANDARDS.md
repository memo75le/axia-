# Standards de contrats API AXIA

Ces règles cadrent les futurs contrats FastAPI/Pydantic. Elles ne déclarent aucun endpoint actuellement opérationnel.

## Conventions

- API REST JSON sur HTTPS derrière une API Gateway.
- Préfixe versionné `/api/v1` ; aucun endpoint ne doit être publié avant revue.
- Identifiant de corrélation transmis sur chaque requête.
- Erreurs JSON stables avec code métier, message public non sensible, détails validés et correlation_id.
- Authentification centralisée ; autorisation vérifiée côté serveur pour chaque ressource et action.
- Pagination explicite pour les collections ; limites de taille et rate limiting.
- Dates ISO 8601 UTC ; montants représentés en unités mineures entières et devise ISO 4217.
- Idempotency-Key obligatoire pour les commandes financières et toute commande non répétable.
- Les webhooks doivent vérifier signature, horodatage, anti-rejeu et idempotence.

## Enveloppe d'erreur de référence

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "La requête est invalide.",
    "correlation_id": "opaque-request-id"
  }
}
```

## Exigences spécifiques financières

- PostgreSQL et transaction ACID pour les écritures financières.
- Ledger à double entrée : chaque écriture équilibrée, immuable et rapprochable.
- Le solde affiché est dérivé du ledger ; pas de modification directe de solde.
- Séparer commandes, événements fournisseur et écritures comptables.
- Aucun crédit sur confirmation frontend ; seule une confirmation serveur vérifiée peut déclencher l'écriture.
- Tests de concurrence, rejeu, timeout, réconciliation et compensation.

## Statut

Standards documentés ; aucun endpoint ni contrat fournisseur n'est présenté comme livré. Les spécifications détaillées seront ajoutées service par service, puis testées.
