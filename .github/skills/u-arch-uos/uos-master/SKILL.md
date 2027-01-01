---
name: uos-master
description: Méga-skill maître du projet UOS.
---

# uos-master

## Activation

`go UOS uos-master` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Microkernel à capacités, 20 sous-systèmes, ABI, hyperviseur, boot mesuré.

Communication modes: go UOS, go UOS audit, go UOS all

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
