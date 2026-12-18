---
name: u-arch-chantier-internet
description: Conçoit la fondation réseau Phase 1 des 20 plateformes.
---

# u-arch-chantier-internet

## Activation

`go UOS u-arch-chantier-internet` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Identité, adressage, transport, mTLS, DNS local, mesh local, probing et tracing.

Communication modes: aucune API publique, hooks phase 2 réservés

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
