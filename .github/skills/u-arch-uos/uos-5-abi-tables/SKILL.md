---
name: uos-5-abi-tables
description: 5 tables ABI — Linux, POSIX, WASI, RTOS and UOS-native
---

# uos-5-abi-tables

## Activation

`go UOS uos-5-abi-tables` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Linux, POSIX, WASI, RTOS and UOS-native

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
