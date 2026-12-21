# Base de données AXIA

PostgreSQL 16 est la base transactionnelle prévue pour le socle AXIA.

- `migrations/` : changements de schéma ordonnés.
- `seeds/` : données de référence non sensibles.
- `../scripts/db-backup.sh` : export logique chiffré.
- `../scripts/db-restore.sh` : restauration explicite.

Règles : ne jamais committer de dumps, secrets ou données personnelles ; tester les migrations sur une base jetable ; conserver les sauvegardes chiffrées hors GitHub ; tester régulièrement les restaurations ; auditer les politiques RLS avant exposition client.

Application locale : `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/migrations/0001_core.sql`, puis le fichier seed.

Cette migration est une fondation de développement, pas un schéma de production homologué.
