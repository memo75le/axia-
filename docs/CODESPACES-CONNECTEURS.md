# AXIA — GitHub Codespaces et connecteurs MCP

Date : 17 décembre 2026  
Branche de préparation : `axia/codespaces-connectors-v1`  
Base : `foundation/axia-core-v1`

## Objectif

Fournir un environnement de développement cohérent pour AXIA dans GitHub Codespaces, avec les extensions VS Code et les définitions des serveurs MCP officiels. Cette configuration ne crée aucun compte externe, ne provisionne aucune base ou infrastructure et ne réalise aucun déploiement.

## Connecteurs déclarés

| Service | Endpoint MCP | Utilité prévue |
| --- | --- | --- |
| GitHub | https://api.githubcopilot.com/mcp/ | Dépôts, code, branches, issues et pull requests |
| Notion | https://mcp.notion.com/mcp | Mémoire de projet, décisions et documentation partagée |
| Vercel | https://mcp.vercel.com | Projets, previews et diagnostics de déploiement |
| Neon | https://mcp.neon.tech/mcp | PostgreSQL, branches de base de données et schéma |
| Railway | https://mcp.railway.com | Services et environnements backend |
| Figma | https://mcp.figma.com/mcp | Maquettes, composants et contexte design |
| PostHog | https://mcp.posthog.com/mcp | Analytics, erreurs et feature flags |

Les URL sont des endpoints distants annoncés par les fournisseurs. Leur présence dans le fichier ne prouve pas que l'authentification est terminée ni que le compte dispose d'un accès.

## Première ouverture

1. Ouvrir le dépôt `memo75le/axia-` dans GitHub Codespaces sur la branche de cette pull request.
2. Laisser Codespaces construire le Dev Container.
3. Dans VS Code, ouvrir la palette de commandes et lancer **MCP: List Servers**.
4. Démarrer les connecteurs nécessaires un par un.
5. Terminer l'authentification OAuth sur le site officiel du fournisseur, puis vérifier que le serveur apparaît comme connecté.
6. Ne connecter que les comptes et espaces de travail nécessaires à la tâche.

Les connexions OAuth et autorisations sont propres à l'utilisateur et à son environnement. Elles ne sont pas enregistrées dans Git.

## Garde-fous financiers et de sécurité

- Aucun jeton, mot de passe, clé API ou secret ne doit être ajouté au dépôt, à ce fichier, à Notion ou à un commit.
- La configuration n'ajoute aucun secret GitHub et ne modifie aucune permission de dépôt.
- La connexion à un serveur n'autorise pas à lancer une action coûteuse.
- Ne pas créer de projet, base, service, compute, stockage, domaine, abonnement ou ressource payante.
- Ne pas lancer de déploiement Vercel ou Railway, ni de migration destructive, ni d'action sur une base de production.
- Vérifier les outils et leurs permissions après authentification. Certains serveurs exposent des opérations d'écriture ou de déploiement.
- Railway, Vercel, Neon et PostHog peuvent proposer des opérations qui consomment des quotas ou entraînent des frais. L'utilisation de ces outils reste interdite pour toute action payante sans validation distincte du propriétaire.
- Pour Neon, travailler sur une branche de développement et non sur une base de production. Privilégier les accès en lecture seule lorsque disponibles.
- Les agents doivent inspecter les diffs, travailler sur des branches isolées et ouvrir des PR en brouillon. Aucun merge dans `main` et aucun déploiement de production automatique.

## Limites connues

- Les connecteurs sont seulement déclarés. L'utilisateur doit ouvrir Codespaces et autoriser chaque service.
- L'authentification OAuth peut ne pas être prise en charge par toutes les versions de clients ou politiques d'organisation.
- Les fonctionnalités et droits réellement disponibles dépendent du compte, du plan du fournisseur et des permissions accordées.
- Cette configuration n'installe pas automatiquement les applications web des fournisseurs et ne garantit pas leur disponibilité.
- Les serveurs distants peuvent évoluer ; vérifier leur documentation officielle avant tout changement d'endpoint.

## Documentation fournisseur

- GitHub MCP : https://github.com/github/github-mcp-server
- Notion MCP : https://developers.notion.com/guides/mcp/overview
- Vercel MCP : https://vercel.com/docs/agent-resources/vercel-mcp
- Neon MCP : https://neon.com/docs/ai/neon-mcp-server
- Railway MCP : https://docs.railway.com/ai/mcp-server
- Figma MCP : https://developers.figma.com/docs/figma-mcp-server/
- PostHog MCP : https://posthog.com/docs/model-context-protocol
- VS Code Dev Containers : https://code.visualstudio.com/docs/devcontainers/containers
- VS Code MCP in Dev Containers : https://code.visualstudio.com/docs/agents/run/manage-mcp-servers
