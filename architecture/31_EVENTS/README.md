# 31 — EVENTS

**Statut : Partiel.** Bus d'événements local au processus ; pas d'event store, de sagas ni de transport distribué.

## Chemins existants dans le dépôt

- [`backend/app/core/events.py`](../../backend/app/core/events.py)
- [`backend/tests/test_memory_events.py`](../../backend/tests/test_memory_events.py)

## Modules

- [`event_bus/`](./event_bus/README.md)
- [`event_store/`](./event_store/README.md)
- [`handlers/`](./handlers/README.md)
- [`sagas/`](./sagas/README.md)
- [`projections/`](./projections/README.md)
- [`snapshots/`](./snapshots/README.md)
