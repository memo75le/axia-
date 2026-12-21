---
name: axia-grounded-citations
description: "Produire une documentation traçable aux sources"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/research/grounded-citations/SKILL.md"
---

# Produire une documentation traçable aux sources

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Associer chaque affirmation externe ou issue de documents à une source précise. Conserver URL, date, version, page/section ou commit. Séparer faits vérifiés, déclarations de source, hypothèses et inférences. Signaler les sources contradictoires et ne pas combler les lacunes silencieusement.

## Livrable et garde-fous
Livrer références vérifiables et tableau des affirmations sensibles. Toute valeur non prouvée reste marquée inconnue, candidate ou à confirmer.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
