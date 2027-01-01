# MP14 — Domaine métier

Modèle métier et règles du domaine AXIA Mobilité.

## Responsabilités
- Entités et invariants métier.
- Règles de validation et événements.
- Décisions réglementaires ou métier à documenter.

## État
La machine d'état des colis est dans [`backend/app/platforms/mp14/delivery.py`](../../../backend/app/platforms/mp14/delivery.py).

**Limite :** prototype en mémoire accessible par une API sandbox de développement, désactivée par défaut. Aucun GPS, dispatch, drone ou stockage durable n'est connecté.

Les transitions sont testées; les identifiants d'acteur ne prouvent pas leur identité ni leur autorisation.

## Fiche plateforme

Fiche plateforme : [MP14 — AXIA Mobilité](../README.md).
