---
name: axia-precommit-review
description: "Vérifier les changements avant commit ou PR"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/requesting-code-review/SKILL.md"
---

# Vérifier les changements avant commit ou PR

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Inspecter le diff complet et les fichiers affectés. Chercher secrets, injections, validation d'entrées insuffisante, accès non autorisé, erreurs I/O non gérées et régressions. Exécuter les tests et contrôles disponibles, comparer aux résultats de base lorsqu'ils existent. Demander une revue indépendante si possible. Ne pas modifier les protections de branche.

## Livrable et garde-fous
Bloquer la livraison en présence d'un défaut critique ou d'un test essentiel en échec. Livrer findings classés, commandes exécutées, résultats et avis de revue ; les suggestions non bloquantes restent séparées.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
