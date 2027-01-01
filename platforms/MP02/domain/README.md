# MP02 — Domaine métier

Modèle métier et règles du domaine AXIA Assurance.

## Responsabilités
- Entités et invariants métier.
- Règles de validation et événements.
- Décisions réglementaires ou métier à documenter.

## État
**Contrat de prévisualisation disponible — non opérationnel.** [`backend/app/platforms/mp02/domain.py`](../../../backend/app/platforms/mp02/domain.py) valide les produits d'assurance sans persistance.

Le modèle refuse les champs inconnus, limite les catégories, les devises et les périodicités. Il ne calcule aucune prime tarifaire, ne fixe aucun montant de garantie, ne souscrit aucune police et ne règle aucun sinistre.

## Fiche plateforme

Fiche plateforme : [MP02 — AXIA Assurance](../README.md).
