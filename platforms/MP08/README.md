# MP08 — AXIA Intelligence

Identifiant canonique du registre AXIA ; il reste stable.

## Périmètre métier documenté

KIMIA (LLM, Vision et Agent) et SANDRA. Le dépôt contient un registre d'agents et un adaptateur Gemini configurable, mais pas de modèle AXIA entraîné ni de système autonome.

**Origine et fiabilité :** périmètre repris des documents AXIA fournis. Il s'agit d'une proposition de cadrage, pas d'une spécification métier validée.

## Structure du module

- [api/](api/README.md)
- [web/](web/README.md)
- [domain/](domain/README.md)
- [tests/](tests/README.md)

## État réel

**Structure + README — fonctions métier non implémentées dans ce dossier.** L'API expose le registre générique et un catalogue de capacités prévues ; elle ne réalise pas les opérations métier décrites ci-dessus.

Les mouvements financiers réels, paiements et transferts restent désactivés tant que les intégrations, contrôles et validations requis ne sont pas terminés.

## Chemins existants dans le dépôt

- [Source détaillée des périmètres proposés](../../docs/AXIA-PLATEFORMES-MP01-MP20.md)
- [Registre des 20 plateformes](../../database/seeds/0001_platforms.sql)
- [Schéma canonique](../../database/migrations/0001_core.sql)
- [Routes génériques de liste et détail](../../backend/app/main.py)
- [Accès au registre PostgreSQL](../../backend/app/db.py)
- [Tests d'intégration du registre](../../backend/tests/test_db_integration.py)
- [État réel du dépôt](../../docs/STATUS-REAL.md)
- [Registre documentaire](../../docs/PLATFORM-REGISTRY.md)

Ces composants sont mutualisés : leur présence ne signifie pas que les fonctions propres à cette plateforme sont disponibles.

## Références sectorielles

Voir les [références d'étude sectorielles](../../docs/PLATFORM-REFERENCE-RESEARCH.md). Elles ne sont ni des exigences validées ni des intégrations effectuées.

## Organisation cible

**Hypothèse de planification : 300 personnes par plateforme**, pas 300 agents logiciels. Voir le [modèle d'organisation et sa répartition exacte](../../docs/OPERATING-MODEL-300-PER-PLATFORM.md). Cela ne décrit pas des effectifs actuellement recrutés.
