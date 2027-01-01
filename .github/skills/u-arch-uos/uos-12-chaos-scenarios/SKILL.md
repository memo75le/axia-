---
name: uos-12-chaos-scenarios
description: 12 scénarios chaos — partition, latence, perte and crash
---

# uos-12-chaos-scenarios

## Activation

`go UOS uos-12-chaos-scenarios` or use this skill directly in U-ARCH/UOS work.

## Responsibility

partition, latence, perte and crash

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
