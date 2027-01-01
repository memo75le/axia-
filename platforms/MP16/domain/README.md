# MP16 — Domaine métier

Modèle métier et règles du domaine AXIA Commerce.

## Responsabilités
- Entités et invariants métier.
- Règles de validation et événements.
- Décisions réglementaires ou métier à documenter.

## État
La logique des annonces temporaires et des offres est dans [`backend/app/platforms/mp16/marketplace.py`](../../../backend/app/platforms/mp16/marketplace.py).

**Limite :** prototype en mémoire ; les routes sandbox sont réservées au développement et désactivées par défaut. Aucun paiement, livraison ou stockage durable n'est connecté.

Les tests couvrent les durées, l'expiration, les offres du vendeur et la réservation après acceptation; cette réservation n'est pas une vente finalisée.

## Fiche plateforme

Fiche plateforme : [MP16 — AXIA Commerce](../README.md).
