---
name: uos-ultimate
description: Méga-skill ultime consolidant U-ARCH and UOS.
---

# uos-ultimate

## Activation

`go UOS uos-ultimate` or use this skill directly in U-ARCH/UOS work.

## Responsibility

107 blocs, 71 algorithmes, 67 000 chemins, vagues and artifacts.

Communication modes: go UOS, go UOS next, go UOS vague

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
