---
name: axia-writing-plans
description: "Produire un plan d'implémentation vérifiable"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "Hermes Agent curated list: writing-plans / plan / executing-plans"
---

# Produire un plan d'implémentation vérifiable

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Découper l'objectif en étapes atomiques, ordonnées par dépendances et risque. Pour chaque tâche, préciser fichiers attendus, prérequis, commandes, tests, critères de fin et points de contrôle humain. Limiter les tâches à un changement cohérent et réversible. Signaler les fichiers inconnus ou les contrats manquants au lieu de les inventer.

## Livrable et garde-fous
Livrer un plan exécutable avec jalons, dépendances, risques et checkpoints. Ne pas exécuter les tâches si l'utilisateur demande seulement un plan.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
