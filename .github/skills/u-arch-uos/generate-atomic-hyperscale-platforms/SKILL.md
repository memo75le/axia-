---
name: generate-atomic-hyperscale-platforms
description: Génère 20 plateformes atomiques hyperscale sans UI ni API publique.
---

# generate-atomic-hyperscale-platforms

## Activation

`go UOS generate-atomic-hyperscale-platforms` or use this skill directly in U-ARCH/UOS work.

## Responsibility

20 plateformes indépendantes, unités vérifiables, contrats internes minimaux, tests and scale.

Communication modes: module interne uniquement, événements internes, contrats internes sans API publique

## Constraints

- Phase 1: no UI, frontend or public API.
- Exactly 20 independent U-ARCH platforms.
- No inter-platform dependency or shared state.
- Idempotent replay, bounded backpressure and internal DLQ.
- Versioned contracts and append-only local audit.

## Acceptance criteria

- Deterministic verification passes.
- Unit and property-based tests exist.
- Contract and independence checks exist.
- Documentation names inputs, outputs, preconditions, postconditions, invariants and typed errors.
