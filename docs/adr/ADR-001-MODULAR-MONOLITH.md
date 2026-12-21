# ADR-001 : Monolithe modulaire comme point de départ

## Décision

Le cœur AXIA reste un monolithe modulaire FastAPI jusqu'à ce qu'une charge ou un
bounded context justifie une séparation microservice.

## Conséquences

- Un déploiement initial simple et réversible.
- Des modules isolés par domaines métier et contrats Pydantic.
- Aucun microservice n'est déclaré actif sans intégration, tests et déploiement observés.
