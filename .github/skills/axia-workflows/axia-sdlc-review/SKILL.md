---
name: axia-sdlc-review
description: "Vérifier indépendamment un livrable et son handoff"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/devops/sdlc-review/SKILL.md (adapted; Kanban-specific tools excluded)"
---

# Vérifier indépendamment un livrable et son handoff

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Lire la demande originale, les critères d'acceptation et le rapport du producteur. Inspecter le livrable réel et exécuter les vérifications pertinentes. Choisir un verdict unique : accepter, demander corrections ou escalader. Les preuves priment sur le résumé du producteur.

## Livrable et garde-fous
Livrer verdict, critères vérifiés, commandes et preuves, défauts classés et raisons d'escalade. Ne pas approuver si les preuves sont absentes ou contradictoires.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
