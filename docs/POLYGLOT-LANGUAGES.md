# Matrice polyglotte AXIA

La matrice couvre les familles demandées : backend/API, frontend web, mobile, data/IA,
infra/DevOps, tests, sécurité, blockchain, IoT/embarqué, migration legacy et DSL/configuration.

## Statuts

- `implemented` : utilisé dans le dépôt et vérifié par un test ou une commande locale.
- `baseline` : conventions, clients ou fichiers présents sans intégration de production.
- `planned` : technologie prévue, à évaluer puis à implémenter.
- `legacy` : migration ou compatibilité, sans nouvelle construction par défaut.
- `not-approved` : aucune intégration réelle sans validation juridique, technique et sécurité.

## Règles

Chaque langage ne devient opérationnel que lorsqu'un contrat, une implémentation, des tests,
une sécurité, une intégration et un statut de déploiement sont vérifiés. Le catalogue exposé par
`GET /api/v1/engineering/languages` est informatif et ne permet aucune exécution distante.
