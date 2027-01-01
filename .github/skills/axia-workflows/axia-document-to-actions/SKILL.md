---
name: axia-document-to-actions
description: "Extraire obligations et tâches de documents"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/productivity/document-to-action-items/SKILL.md"
---

# Extraire obligations et tâches de documents

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Inventorier les documents et versions avant extraction. Conserver la provenance page/section, les dates, montants, obligations, interdictions, signatures et incertitudes. Vérifier les sommes et contradictions. Transformer uniquement les obligations explicites en actions proposées ; ne jamais inventer propriétaire ou échéance.

## Livrable et garde-fous
Livrer faits extraits, tâches proposées, citations de source et contradictions. Toute écriture dans un tracker externe exige une approbation explicite et une vérification après écriture.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
