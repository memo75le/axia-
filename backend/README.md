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
- Prototype MP01 du registre de portefeuille en mémoire avec transferts internes idempotents ; non connecté à une API, une base durable ou un fournisseur de paiement.

## Lancer en local
À la racine : `cp .env.example .env`, définir un mot de passe local, puis `docker compose up --build`.
L'API écoute sur `http://localhost:8000`; documentation OpenAPI sur `/docs`.

## Limites connues
Le bus et la mémoire sont locaux au processus (pas distribués). L'authentification, RBAC, RLS, files persistantes, IA/LLM, exécution d'agents, chiffrement applicatif et déploiement de production ne sont pas inclus. Ne pas exposer publiquement avant revue sécurité.
