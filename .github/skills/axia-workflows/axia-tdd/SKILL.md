---
name: axia-tdd
description: "Développer avec RED-GREEN-REFACTOR"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/test-driven-development/SKILL.md"
---

# Développer avec RED-GREEN-REFACTOR

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Pour un comportement nouveau ou corrigé, écrire d'abord un test minimal qui échoue pour la bonne raison. Exécuter ce test et conserver la preuve RED. Implémenter le changement minimal, exécuter le test GREEN, puis la suite de régression. Refactoriser seulement après GREEN et garder les tests verts. Les exceptions (prototype jetable, génération, configuration) nécessitent accord explicite.

## Livrable et garde-fous
Livrer test ajouté, preuve de l'échec initial, preuve de réussite et résultats de régression. Ne jamais prétendre qu'un test a été exécuté s'il ne l'a pas été.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
