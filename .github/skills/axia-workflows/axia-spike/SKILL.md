---
name: axia-spike
description: "Valider une hypothèse par expérience jetable"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/spike/SKILL.md"
---

# Valider une hypothèse par expérience jetable

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Décomposer la question en 2 à 5 hypothèses vérifiables. Prioriser le risque qui pourrait invalider l'approche. Choisir une expérience isolée, fixer un résultat observable et des critères de verdict avant de construire. Garder le prototype séparé du chemin de production ; ne pas importer le code jetable sans revue.

## Livrable et garde-fous
Livrer protocole, résultats observés, limites et verdict (validé, invalidé ou inconclusif). Archiver les résultats utiles ; ne pas présenter un spike comme une implémentation de production.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
