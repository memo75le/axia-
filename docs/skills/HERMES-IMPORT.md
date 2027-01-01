# Import et adaptation des Skills Hermes Agent

## Provenance

- Document source fourni par l'utilisateur : `hermes-skills-for-claude-code.md`, préparé le 1 juin 2026.
- Dépôt source vérifié : https://github.com/NousResearch/hermes-agent
- Branche source observée : `main`
- Arbre source consulté : `473331364f7b1d7c68c65b0eec701fc320c62e36`
- Licence source : MIT (voir `LICENSES/NOUSRESEARCH-HERMES-AGENT-MIT.txt`).

Le document fourni mentionne une sélection de compétences pour Claude Code. Plusieurs chemins de son index ne correspondent plus aux fichiers du dépôt source actuel. Le présent import ne prétend donc pas être une copie exhaustive des 133 Skills mentionnés dans ce document.

## Procédures adaptées dans AXIA

| Skill AXIA | Source |
|---|---|
| `axia-brainstorming` | brainstorming / writing-plans |
| `axia-writing-plans` | writing-plans / plan / executing-plans |
| `axia-tdd` | test-driven-development |
| `axia-systematic-debugging` | systematic-debugging |
| `axia-precommit-review` | requesting-code-review |
| `axia-github-workflow` | github / github-pr-workflow / github-issues |
| `axia-codebase-inspection` | codebase-inspection |
| `axia-spike` | spike |
| `axia-exploratory-qa` | dogfood |
| `axia-architecture-diagrams` | architecture-diagram |
| `axia-grounded-citations` | grounded-citations |
| `axia-document-to-actions` | document-to-action-items |
| `axia-parallel-agents` | subagent-driven-development / dispatching-parallel-agents |
| `axia-simplify-code` | simplify-code |
| `axia-sdlc-review` | sdlc-review |

Les procédures sont adaptées aux règles du dépôt AXIA. Les dépendances spécifiques à des outils Hermes/Claude, Kanban ou à un environnement non présent ne sont pas considérées comme installées.

## Exclusions ou adaptations nécessaires

- `claude-code`, `codex`, `opencode` : procédures d'outils externes, pas des Skills AXIA génériques.
- `github-auth` : aucune manipulation de credentials, tokens ou permissions n'est automatisée.
- `scrapling-official` : non importé ; aucune tentative de contourner des protections de sites.
- Les anciens chemins `brainstorming`, `writing-plans`, `executing-plans`, `tdd`, `diagnose` etc. du document utilisateur sont traités comme références de l'index fourni ; les versions AXIA sont adaptées et identifiées comme telles.
- Les Skills spécialisés Apple, email, réseaux sociaux, multimédia, bureautique ou productivité personnelle ne sont pas inclus dans ce lot de construction AXIA.

## Règle de licence

Les procédures AXIA sont des adaptations originales inspirées des objectifs des Skills listés et des fichiers MIT consultés. Le texte MIT d'origine est conservé à titre de notice d'attribution. Les noms, versions et auteurs upstream sont référencés dans chaque fichier adapté lorsque pertinent.
