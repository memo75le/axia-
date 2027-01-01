# MP03 — Domaine métier

Modèle métier et règles du domaine AXIA Santé.

## Responsabilités
- Entités et invariants métier.
- Règles de validation et événements.
- Décisions réglementaires ou métier à documenter.

## État
**Contrat de prévisualisation disponible — non opérationnel.** [`backend/app/platforms/mp03/domain.py`](../../../backend/app/platforms/mp03/domain.py) valide les formes d'une demande de rendez-vous sans stockage.

Les contrôles portent sur les références, les bornes de durée, le fuseau horaire obligatoire et la présence d'un indicateur de consentement. Ils ne constituent pas une validation clinique, une preuve de consentement, une réservation ou un diagnostic.

## Fiche plateforme

Fiche plateforme : [MP03 — AXIA Santé](../README.md).
