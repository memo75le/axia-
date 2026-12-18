---
name: uos-api-catalog
description: Catalogue de 67 000 chemins API UOS.
---

# uos-api-catalog

## Activation

`go UOS uos-api-catalog` or use this skill directly in U-ARCH/UOS work.

## Responsibility

33 420 chemins internes et 33 580 externes, tous non exposés en phase 1.

Communication modes: tests contrat, tests erreur, audit du compte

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
