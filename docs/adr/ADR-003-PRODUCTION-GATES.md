# ADR-003 : Portes obligatoires avant production

## Décision

Une fonction est déclarée production-ready seulement après intégration réelle, tests,
sécurité, observabilité, sauvegarde/restauration, revue et statut de déploiement.

## Conséquences

- Les routes financières, médicales, transport, IoT, IA et données personnelles restent bloquées.
- Les contrôles doivent être validés par environnement, tenant, région et rôle.
- Les feature flags et rollbacks doivent être réversibles.
