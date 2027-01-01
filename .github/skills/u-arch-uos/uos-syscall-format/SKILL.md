---
name: uos-syscall-format
description: Format exact des 8 000 syscalls — YAML, Rust, JSON Schema, 16 000 tests
---

# uos-syscall-format

## Activation

`go UOS uos-syscall-format` or use this skill directly in U-ARCH/UOS work.

## Responsibility

YAML, Rust, JSON Schema, 16 000 tests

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
