---
name: axia-architecture-diagrams
description: "Documenter une architecture avec diagrammes lisibles"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/creative/architecture-diagram/SKILL.md"
---

# Documenter une architecture avec diagrammes lisibles

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Construire le diagramme depuis les composants, contrats et dépendances vérifiés. Séparer les espaces AXIA, les 20 plateformes, U-ARCH/UOS, KIMIA et services partagés. Distinguer composants existants, proposés et non vérifiés par une légende. Ne pas dessiner une intégration comme active sans preuve.

## Livrable et garde-fous
Livrer source éditable SVG/HTML ou Mermaid, légende des statuts, date, sources et liste des inconnues. Vérifier que les flèches ne suggèrent pas des dépendances interdites.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
