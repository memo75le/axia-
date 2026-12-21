---
name: uos-rollback-protection
description: Protection anti-rollback — Compteur monotonic et TPM
---

# uos-rollback-protection

## Activation

`go UOS uos-rollback-protection` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Compteur monotonic et TPM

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
