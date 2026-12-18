---
name: uos-license-governance
description: Licence and gouvernance — Apache 2.0, DCO and CoC
---

# uos-license-governance

## Activation

`go UOS uos-license-governance` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Apache 2.0, DCO and CoC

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
