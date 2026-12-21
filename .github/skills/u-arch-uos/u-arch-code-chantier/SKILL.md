---
name: u-arch-code-chantier
description: Produit le code réel du chantier internet.
---

# u-arch-code-chantier

## Activation

`go UOS u-arch-code-chantier` or use this skill directly in U-ARCH/UOS work.

## Responsibility

Rust, Go, TypeScript, Python, Shell, Nix, Docker, Protobuf and CI.

Communication modes: build solo, tests solo, chaos local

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
