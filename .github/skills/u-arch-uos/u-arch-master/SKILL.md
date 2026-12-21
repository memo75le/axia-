---
name: u-arch-master
description: Méga-skill maître du projet U-ARCH.
---

# u-arch-master

## Activation

`go UOS u-arch-master` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Contexte immuable, 20 plateformes, phase 1, phase 2, invariants et commandes.

Communication modes: go U-ARCH, go U-ARCH audit, go U-ARCH all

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
