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
- [`architecture/`](architecture/README.md) : systèmes 00 à 55 avec leur statut et les liens vers les composants déjà présents.
- [`docs/ENGINEERING-STANDARDS.md`](docs/ENGINEERING-STANDARDS.md) : pratiques communes aux 20 plateformes.
- [`docs/POLYGLOT-LANGUAGES.md`](docs/POLYGLOT-LANGUAGES.md) : matrice des langages, usages et statuts.
- [`docs/NAVIGATION-SETTINGS.md`](docs/NAVIGATION-SETTINGS.md) : navigation, menus, raccourcis et niveaux de paramètres.
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) : architecture technique cible et état réel vérifiable.
- `backend/` : socle serveur.
- `database/` : migrations, données de référence et procédures.
- `scripts/` : sauvegarde et restauration.
- `infra/` : infrastructure locale.
- `docs/` : architecture et état réel.

## Références AXIA
- [Plateformes MP01–MP20 et trois espaces](docs/AXIA-PLATEFORMES-MP01-MP20.md)
- [Arborescence détaillée des systèmes 00 à 55](docs/AXIA-ARBORESCENCE-DETAILLEE.md)
- [Parcours client](docs/AXIA-PARCOURS-CLIENT.md)
- [Code existant dans le projet](docs/AXIA-CODE-EXISTANT.md)
- [Documents juridiques et business](docs/AXIA-JURIDIQUE-BUSINESS.md)
- [Références sectorielles des plateformes](docs/PLATFORM-REFERENCE-RESEARCH.md)

## Démarrage local
1. Copier `.env.example` vers `.env` et remplacer le mot de passe local.
2. Lancer `docker compose up -d db`.
3. Appliquer `database/migrations/0001_core.sql`.
4. Charger `database/seeds/0001_platforms.sql`.

## Régénérer l'arborescence canonique
```bash
python3 scripts/build_architecture.py
```

## Régénérer les fiches plateformes
```bash
python3 scripts/build_platform_docs.py
```

## Sécurité
GitHub versionne le code et les migrations, pas les données vivantes. Les sauvegardes chiffrées doivent être stockées hors du dépôt. Ne jamais committer de secrets, dumps ou données personnelles. Authentification, autorisations, RLS, supervision et conformité restent à implémenter et auditer avant production. Aucun paiement ou transfert réel n'est activé.
