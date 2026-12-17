# Backend AXIA — OS KIMIA Core v0.1

## Runtime livré dans cette tranche
- API FastAPI avec liveness et readiness.
- Noyau KIMIA : démarrage/arrêt déterministes.
- Registre d'agents explicite (aucun chargement dynamique de code).
- Bus d'événements en mémoire pour une instance unique.
- Mémoire de travail volatile, bornée ; PostgreSQL reste la mémoire durable.
- Superviseur SANDRA initial : état local uniquement, sans LLM ni action autonome.
- Registre MP01–MP20 lu depuis PostgreSQL.
- Découverte authentifiée des outils prévus par plateforme via `/api/v1/platforms/{code}/tools` ; ce catalogue ne rend aucune fonction métier exécutable.
- Catalogue de 300 profils spécialisés par plateforme via `/api/v1/platforms/{code}/agents`.
- Génération réelle de propositions de code par profil via `POST /api/v1/platforms/{code}/agents/{agent_id}/code` ; requiert `agent:run` et `GEMINI_API_KEY`/`GEMINI_MODEL`. Les réponses sont bornées aux quatre dossiers de la plateforme et ne sont pas appliquées automatiquement.

## Lancer en local
À la racine : `cp .env.example .env`, définir un mot de passe local, puis `docker compose up --build`.
L'API écoute sur `http://localhost:8000`; documentation OpenAPI sur `/docs`.

## Limites connues
Le bus et la mémoire sont locaux au processus (pas distribués). Le runtime ne donne pas aux agents d'accès en écriture au dépôt, d'exécution de commandes ou de déploiement. L'authentification, RBAC, RLS, files persistantes, quotas LLM, chiffrement applicatif et déploiement de production restent à compléter. Ne pas exposer publiquement avant revue sécurité.
