---
name: axia-parallel-agents
description: "Déléguer un travail parallèle sans conflit"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "Hermes Agent curated list: subagent-driven-development / dispatching-parallel-agents"
---

# Déléguer un travail parallèle sans conflit

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Décomposer le travail en lots indépendants avec fichiers et contrats de sortie distincts. Attribuer un responsable par zone, partager les invariants et les critères de test, éviter les modifications concurrentes sur les mêmes fichiers. Faire relire par un contexte indépendant ; consolider les résultats sans fusion automatique.

## Livrable et garde-fous
Livrer matrice lots/agents, dépendances, fichiers possédés, résultats et conflits. Si les lots ne sont pas indépendants, les séquencer plutôt que forcer le parallélisme.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
