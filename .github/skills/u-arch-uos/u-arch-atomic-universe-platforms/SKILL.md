---
name: u-arch-atomic-universe-platforms
description: Génère 20 plateformes atomiques à l’échelle univers.
---

# u-arch-atomic-universe-platforms

## Activation

`go UOS u-arch-atomic-universe-platforms` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Précision atomique, multi-région logique, horloges locales et sans consensus global.

Communication modes: contrats internes typés, événements internes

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
