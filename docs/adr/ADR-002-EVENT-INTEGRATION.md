# ADR-002 : Bus événementiel en extension progressive

## Décision

Le bus en processus est accepté pour le développement. Kafka, NATS, RabbitMQ ou Pulsar
ne sont sélectionnés qu'après contraintes de livraison, disponibilité et exploitation.

## Conséquences

- Les événements restent volatiles dans le runtime actuel.
- Toute publication durable exige outbox, identité d'événement, retry, DLQ et observabilité.
- Aucun fournisseur externe n'est présenté comme connecté par défaut.
