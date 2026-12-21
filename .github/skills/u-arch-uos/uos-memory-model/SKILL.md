---
name: uos-memory-model
description: Modèle mémoire formel — Cat, herd7 and TLA+
---

# uos-memory-model

## Activation

`go UOS uos-memory-model` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Cat, herd7 and TLA+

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
