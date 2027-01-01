---
name: uos-observability-solo
description: Observabilité locale — Logs, traces and metrics sans UI
---

# uos-observability-solo

## Activation

`go UOS uos-observability-solo` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Logs, traces and metrics sans UI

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
