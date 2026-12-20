---
name: axia-github-workflow
description: "Gérer issues, branches, commits et pull requests AXIA"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/github/SKILL.md; liste utilisateur: github-pr-workflow, github-issues, github-code-review"
---

# Gérer issues, branches, commits et pull requests AXIA

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Avant action, vérifier l'authentification et lire le contexte complet de l'issue/PR et ses discussions. Rechercher les doublons. Créer une branche dédiée depuis la base confirmée, limiter les changements au périmètre, utiliser des commits explicites, lier issue et PR, vérifier les contrôles CI par lecture fraîche. Ne pas confondre PR ouverte, approuvée, fusionnée et déployée.

## Livrable et garde-fous
Rapporter branche, commit SHA, fichiers, tests, état CI et URL PR. Interdiction de merger, déployer, changer permissions/règles/secrets ou lancer des coûts sans autorisation humaine.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
