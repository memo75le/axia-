# MP14 — AXIA Mobilité

Identifiant canonique du registre AXIA ; il reste stable.

## Périmètre métier documenté

Taxi/VTC, livraison, suivi de colis et usages de drones.

**Origine et fiabilité :** périmètre repris des documents AXIA fournis. Il s'agit d'une proposition de cadrage, pas d'une spécification métier validée.

## Structure du module

- [api/](api/README.md)
- [web/](web/README.md)
- [domain/](domain/README.md)
- [tests/](tests/README.md)

## État réel

**Prototype sandbox limité.** Le suivi des livraisons est relié au backend, sans GPS, dispatch ni stockage durable. Le contrat métier peut aussi être prévisualisé sans sauvegarde.

La machine d'état exige l'ordre création → acceptation → prise en charge → transit → livraison; une annulation n'est possible qu'avant la prise en charge. La chronologie est monotone et horodatée en UTC. Les acteurs sont des références déclarées, pas des identités authentifiées dans cette machine.

Les mouvements financiers réels, paiements et transferts restent désactivés tant que les intégrations, contrôles et validations requis ne sont pas terminés.

## Chemins existants dans le dépôt

- [Machine d’état de livraison en mémoire](../../backend/app/platforms/mp14/delivery.py)
- [Contrat métier de cette plateforme](../../backend/app/platforms/mp14/domain.py)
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
