---
name: uos-hardware-discovery
description: Découverte matériel — ACPI, DT, PCI and USB
---

# uos-hardware-discovery

## Activation

`go UOS uos-hardware-discovery` or use this skill directly in U-ARCH/UOS work.

## Responsibility

ACPI, DT, PCI and USB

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
