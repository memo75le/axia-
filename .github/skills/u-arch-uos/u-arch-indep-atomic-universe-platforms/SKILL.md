---
name: u-arch-indep-atomic-universe-platforms
description: Génère 20 plateformes strictement indépendantes.
---

# u-arch-indep-atomic-universe-platforms

## Activation

`go UOS u-arch-indep-atomic-universe-platforms` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Aucune dépendance inter-plateformes, aucun état partagé, piles autonomes complètes.

Communication modes: module interne uniquement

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
