---
name: uos-emulator
description: Émulation — QEMU ARM64, x86 and RISC-V
---

# uos-emulator

## Activation

`go UOS uos-emulator` or use this skill directly in U-ARCH/UOS work.

## Responsibility

QEMU ARM64, x86 and RISC-V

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
