---
name: axia-systematic-debugging
description: "Diagnostiquer la cause racine avant correction"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/systematic-debugging/SKILL.md"
---

# Diagnostiquer la cause racine avant correction

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Reproduire le symptôme avec une boucle courte et déterministe. Lire les erreurs et traces complètes, localiser le chemin d'exécution, formuler des hypothèses et les tester une par une. Ne pas appliquer de correctif sans cause racine démontrée. Si le problème n'est pas reproductible, collecter des éléments au lieu de deviner.

## Livrable et garde-fous
Livrer reproduction, cause racine, correctif minimal, tests avant/après et risques résiduels. Distinguer panne confirmée, hypothèse et simple suspicion.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
