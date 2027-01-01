---
name: u-arch-internet-tree
description: Produit l’arborescence de 27 000 feuilles atomiques.
---

# u-arch-internet-tree

## Activation

`go UOS u-arch-internet-tree` or use this skill directly in U-ARCH/UOS work.

## Responsibility

20 dépôts, 14 sous-systèmes réseau, 1 350 feuilles par dépôt.

Communication modes: arborescence interne, manifests declaratifs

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
