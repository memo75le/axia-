---
name: axia-brainstorming
description: "Clarifier un besoin AXIA avant toute modification"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "Hermes Agent curated list: brainstorming (reference list dated 2026-06-01; original path no longer present in current upstream tree)"
---

# Clarifier un besoin AXIA avant toute modification

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Avant de coder, reformuler le résultat attendu, les utilisateurs, les contraintes AXIA et les critères de réussite. Lister les inconnues, distinguer faits, hypothèses et décisions à prendre. Proposer 2 à 3 options réellement différentes avec avantages, coûts, risques et impacts sur les 20 plateformes. Ne pas transformer une idée en décision validée sans accord du propriétaire.

## Livrable et garde-fous
Livrer un brief court, options, recommandation argumentée, critères d'acceptation et questions bloquantes. Si une décision structurante est nécessaire, demander validation avant d'écrire du code.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
