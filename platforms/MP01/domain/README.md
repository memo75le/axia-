# MP01 — Domaine métier

Modèle métier et règles du domaine AXIA Finance.

## Responsabilités
- Entités et invariants métier.
- Règles de validation et événements.
- Décisions réglementaires ou métier à documenter.

## État
Le premier noyau de portefeuille est dans [`backend/app/platforms/mp01/wallet.py`](../../../backend/app/platforms/mp01/wallet.py) : comptes immuables et transferts internes idempotents en mémoire.

**Limite importante :** ce noyau est un prototype de domaine, sans persistance, API ni intégration Mobile Money/banque. Il ne déplace pas d'argent réel et n'est pas prêt pour la production.

## Fiche plateforme

Fiche plateforme : [MP01 — AXIA Finance](../README.md).
