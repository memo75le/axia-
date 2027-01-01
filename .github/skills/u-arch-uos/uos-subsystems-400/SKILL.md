---
name: uos-subsystems-400
description: 20 tables de 400 syscalls — 8 000 syscalls nommés
---

# uos-subsystems-400

## Activation

`go UOS uos-subsystems-400` or use this skill directly in U-ARCH/UOS work.

## Responsibility

8 000 syscalls nommés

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
