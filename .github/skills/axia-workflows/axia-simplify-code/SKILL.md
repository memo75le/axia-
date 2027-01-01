---
name: axia-simplify-code
description: "Simplifier un changement sans modifier son comportement"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/simplify-code/SKILL.md"
---

# Simplifier un changement sans modifier son comportement

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Après validation fonctionnelle, rechercher duplication, complexité inutile, abstractions prématurées et allocations superflues. Préserver les invariants et l'API. Ne pas élargir le périmètre en corrigeant des problèmes non liés. Comparer tests et mesures avant/après.

## Livrable et garde-fous
Livrer diff limité, justification de chaque simplification, tests de non-régression et métriques si performance visée. Ne pas appliquer automatiquement à une demande d'implémentation sans revue.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
