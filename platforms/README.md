# Plateformes AXIA — MP01 à MP20

Chaque dossier `MPxx` contient la fiche de plateforme et ses sous-dossiers `api/`, `web/`,
`domain/`, `tests/` plus `PLATFORM_COMPLETION.yaml`.

## Les 20 plateformes

| Code | Nom | État réel (29/12/2026) |
|---|---|---|
| MP01 | AXIA Finance | Prototype sandbox (wallet en mémoire), aucune opération réelle |
| MP02 | AXIA Assurance | SCAFFOLD_ONLY |
| MP03 | AXIA Santé | SCAFFOLD_ONLY |
| MP04 | AXIA Science | SCAFFOLD_ONLY |
| MP05 | AXIA Éducation | SCAFFOLD_ONLY |
| MP06 | AXIA Territoire | SCAFFOLD_ONLY |
| MP07 | AXIA Tech | SCAFFOLD_ONLY |
| MP08 | AXIA Intelligence | SCAFFOLD_ONLY |
| MP09 | AXIA Connect | Contrat validable, pas de workflow métier |
| MP10 | AXIA Industrie | SCAFFOLD_ONLY |
| MP11 | AXIA Énergie | SCAFFOLD_ONLY |
| MP12 | AXIA Défense | SCAFFOLD_ONLY |
| MP13 | AXIA Planète | SCAFFOLD_ONLY |
| MP14 | AXIA Mobilité | Prototype sandbox (suivi de livraison en mémoire) |
| MP15 | AXIA Médias | SCAFFOLD_ONLY |
| MP16 | AXIA Commerce | Prototype sandbox (annonces et offres en mémoire) |
| MP17 | AXIA État | SCAFFOLD_ONLY |
| MP18 | AXIA Social | SCAFFOLD_ONLY |
| MP19 | AXIA Loisirs | SCAFFOLD_ONLY |
| MP20 | AXIA Exploration | SCAFFOLD_ONLY |

## Références

- Registre canonique : [`docs/PLATFORM-REGISTRY.md`](../docs/PLATFORM-REGISTRY.md)
- Spécifications : [`docs/PLATFORM-SPECIFICATIONS.md`](../docs/PLATFORM-SPECIFICATIONS.md)
- Architecture : [`docs/architecture/AXIA_CANONICAL_ARCHITECTURE.md`](../docs/architecture/AXIA_CANONICAL_ARCHITECTURE.md)
- Contrats backend : `backend/app/platforms/mpXX/domain.py`
- Seed base de données : `database/seeds/0001_platforms.sql`

## Règles

- Ne pas confondre les 20 plateformes MP01–MP20, les 12 entités commerciales et les 56 systèmes
  historiques 00–55 (trois nomenclatures distinctes).
- Un dossier de plateforme n'est pas une fonction opérationnelle. Statuts explicites uniquement.
- Aucune opération financière, médicale ou réglementée réelle tant que les validations requises
  ne sont pas fournies.
