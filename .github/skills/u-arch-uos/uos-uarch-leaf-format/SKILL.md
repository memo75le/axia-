---
name: uos-uarch-leaf-format
description: Format exact des 27 000 feuilles U-ARCH — spec, invariants, impl, tests and benchmarks
---

# uos-uarch-leaf-format

## Activation

`go UOS uos-uarch-leaf-format` or use this skill directly in U-ARCH/UOS work.

## Responsibility

spec, invariants, impl, tests and benchmarks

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
