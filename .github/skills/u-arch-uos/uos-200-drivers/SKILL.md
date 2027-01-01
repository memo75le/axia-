---
name: uos-200-drivers
description: Catalogue de 200 drivers — 30 implémentations réelles phase 1
---

# uos-200-drivers

## Activation

`go UOS uos-200-drivers` or use this skill directly in U-ARCH/UOS work.

## Responsibility

30 implémentations réelles phase 1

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
