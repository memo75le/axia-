# MP09 — AXIA Connect

Identifiant canonique du registre AXIA ; il reste stable.

## Périmètre métier documenté

Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence.

**Origine et fiabilité :** périmètre repris des documents AXIA fournis. Il s'agit d'une proposition de cadrage, pas d'une spécification métier validée.

## Structure du module

- [api/](api/README.md)
- [web/](web/README.md)
- [domain/](domain/README.md)
- [tests/](tests/README.md)

## État réel

**Contrat métier validable uniquement.** L'API peut prévisualiser et normaliser les données selon ce contrat, sans les sauvegarder. Les workflows métier décrits ci-dessus ne sont pas implémentés.

Le contrat vérifie les métadonnées d'un connecteur, une liste de capacités et, facultativement, une référence de secret au format `secret://`. Cette référence n'est pas résolue; la valeur du secret ne doit jamais être envoyée. La valeur de statut est une déclaration, pas une preuve de connexion effective.

Les mouvements financiers réels, paiements et transferts restent désactivés tant que les intégrations, contrôles et validations requis ne sont pas terminés.

## Chemins existants dans le dépôt

- [Contrat métier de cette plateforme](../../backend/app/platforms/mp09/domain.py)
- [Source détaillée des périmètres proposés](../../docs/AXIA-PLATEFORMES-MP01-MP20.md)
- [Registre des 20 plateformes](../../database/seeds/0001_platforms.sql)
- [Schéma canonique](../../database/migrations/0001_core.sql)
- [Routes génériques de liste et détail](../../backend/app/main.py)
- [Contrats validables sans persistance](../../backend/app/platforms/domain_registry.py)
- [Profil d'ingénierie partagé](../../backend/app/core/platform_engineering.py)
- [Standards d'ingénierie](../../docs/ENGINEERING-STANDARDS.md)
- [Matrice polyglotte](../../docs/POLYGLOT-LANGUAGES.md)
- [Accès au registre PostgreSQL](../../backend/app/db.py)
- [Tests d'intégration du registre](../../backend/tests/test_db_integration.py)
- [État réel du dépôt](../../docs/STATUS-REAL.md)
- [Registre documentaire](../../docs/PLATFORM-REGISTRY.md)

Ces composants sont mutualisés : leur présence ne signifie pas que les fonctions propres à cette plateforme sont disponibles.

## Références sectorielles

Voir les [références d'étude sectorielles](../../docs/PLATFORM-REFERENCE-RESEARCH.md). Elles ne sont ni des exigences validées ni des intégrations effectuées.
