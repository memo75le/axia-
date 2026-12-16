# AXIA — fondation technique

**Entité :** AXIA Imperium Kimia Global · **Marque :** AXIA  
**État :** fondation initiale en développement — non-production.

Ce dépôt héberge le socle commun : registre des plateformes, base PostgreSQL, migrations, scripts de sauvegarde et documentation.

## Espaces distincts
- **AXIA Catalogue** : vitrine publique.
- **AXIA Console** : espace client.
- **AXIA Console-Dev** : espace interne de développement et d'administration.

## Structure
- `platforms/` : fiches des 20 plateformes canoniques.
- `backend/` : socle serveur.
- `database/` : migrations, données de référence et procédures.
- `scripts/` : sauvegarde et restauration.
- `infra/` : infrastructure locale.
- `docs/` : architecture et état réel.

## Démarrage local
1. Copier `.env.example` vers `.env` et remplacer le mot de passe local.
2. Lancer `docker compose up -d db`.
3. Appliquer `database/migrations/0001_core.sql`.
4. Charger `database/seeds/0001_platforms.sql`.

## Sécurité
GitHub versionne le code et les migrations, pas les données vivantes. Les sauvegardes chiffrées doivent être stockées hors du dépôt. Ne jamais committer de secrets, dumps ou données personnelles. Authentification, autorisations, RLS, supervision et conformité restent à implémenter et auditer avant production. Aucun paiement ou transfert réel n'est activé.
