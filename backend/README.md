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
- Prototype MP01 du registre de portefeuille en mémoire avec transferts internes idempotents ; non connecté à une base durable ou un fournisseur de paiement.
- API sandbox MP01 activable explicitement en environnement `development` par `AXIA_MP01_WALLET_SANDBOX=true` : comptes fictifs et transferts internes en mémoire ; désactivée par défaut, sans paiement réel ni persistance.
- Page du catalogue web statique à `/catalogue/`, connectée au registre public ; client Go standard library dans `packages/go/axia-client`.
- MP16 : catalogue sandbox d'annonces temporaires et négociation d'offres en mémoire ; sans paiement/livraison, persistance ou activation par défaut.
- MP14 : suivi sandbox des livraisons par transitions d'état ; aucun GPS, dispatch ni pilotage de drone.

## Lancer en local
À la racine : `cp .env.example .env`, définir un mot de passe local, puis `docker compose up --build`.
L'API écoute sur `http://localhost:8000`; documentation OpenAPI sur `/docs`.

## Limites connues
Le bus et la mémoire sont locaux au processus (pas distribués). L'authentification, RBAC, RLS, files persistantes, IA/LLM, exécution d'agents, chiffrement applicatif et déploiement de production ne sont pas inclus. Ne pas exposer publiquement avant revue sécurité.
