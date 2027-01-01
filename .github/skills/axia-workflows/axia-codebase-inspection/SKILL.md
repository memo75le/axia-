---
name: axia-codebase-inspection
description: "Auditer la structure et l'état réel d'un dépôt"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/codebase-inspection/SKILL.md"
---

# Auditer la structure et l'état réel d'un dépôt

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Inventorier répertoires, langages, fichiers, fichiers vides, code généré, doublons, dépendances, scripts, tests et workflows. Exclure .git, node_modules, caches et artefacts de build. Distinguer squelette, prototype, code non testé et fonctionnalité validée. Identifier la source de vérité et les zones de propriété sans déplacer ni réorganiser.

## Livrable et garde-fous
Livrer inventaire reproductible, métriques, zones à risque, trous de tests et commandes utilisées. Ne pas conclure qu'un fichier vide ou un prototype est un bug d'exécution sans preuve.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
