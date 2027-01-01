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

## AXIA ID — compte client et organisations

La PR #93 ajoute un flux OIDC Authorization Code + PKCE, validation du jeton d'identité RS256, sessions opaques révocables en base, cookies HttpOnly/Secure, contrôle CSRF, création d'organisations, changement d'espace, invitations à usage unique et demandes d'accès aux plateformes.

- Routes : `/api/v1/identity/config`, `/login`, `/callback`, `/logout`, `/me`, `/organizations`, `/organizations/{id}/invitations`, `/invitations/accept`, `/platform-access`.
- Migration : `database/migrations/0003_customer_identity.sql`.
- Portail public : `/account/`.
- Console client protégée par session : `/console/`.
- Configuration : `AXIA_OIDC_ISSUER`, `AXIA_OIDC_CLIENT_ID`, `AXIA_OIDC_CLIENT_SECRET` (facultatif pour client public), `AXIA_OIDC_REDIRECT_URI`, `AXIA_SESSION_SECRET`, `AXIA_ALLOW_REGISTRATION`.
- Un realm Keycloak de développement est fourni via `docker-compose.identity.yml`; il n'est pas démarré ni provisionné automatiquement.
- Pour une base déjà créée, appliquer explicitement la migration 0003 : les scripts init PostgreSQL ne rejouent pas les migrations sur un volume existant.

Exemple local : démarrer Keycloak avec `docker compose -f docker-compose.identity.yml up -d`, puis lancer l'API depuis l'hôte avec `AXIA_OIDC_ISSUER=http://localhost:8080/realms/axia`, `AXIA_OIDC_CLIENT_ID=axia-console`, `AXIA_OIDC_REDIRECT_URI=http://localhost:8000/api/v1/identity/callback`, `AXIA_ALLOW_REGISTRATION=true` et `AXIA_REQUIRE_VERIFIED_EMAIL=false` (uniquement pour le realm de test). Générer un `AXIA_SESSION_SECRET` aléatoire. Le realm local n'est pas adapté à la production.

## Limites connues

Le bus et la mémoire sont locaux au processus (pas distribués). L'identité dépend encore d'un fournisseur OIDC effectivement configuré et d'une base migrée. Le SMS OTP, la vérification téléphone, la livraison e-mail des invitations, la récupération et fermeture/export du compte, l'approbation administrative des accès et l'activation des abonnements restent à compléter. Les permissions Console-Dev, les files persistantes, l'IA/LLM, l'exécution d'agents, le chiffrement applicatif complet et le déploiement de production exigent encore des travaux et une revue sécurité. Ne pas exposer publiquement avant revue sécurité.