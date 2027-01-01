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

**Contrat métier validable uniquement.** L'API peut prévisualiser et normaliser les données selon ce contrat, sans les sauvegarder. Les workflows métier décrits ci-dessus ne sont pas implémentés.

Le contrat de métadonnées décrit un artefact, son type de tâche, une provenance déclarée et un score de 0 à 1. La validation ne mesure pas ce score, ne vérifie pas la provenance, n'exécute pas de modèle et n'accorde aucun accès à un agent.

Les mouvements financiers réels, paiements et transferts restent désactivés tant que les intégrations, contrôles et validations requis ne sont pas terminés.

## Chemins existants dans le dépôt

- [Contrat métier de cette plateforme](../../backend/app/platforms/mp08/domain.py)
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
