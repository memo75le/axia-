---
name: uos-fuzz-corpus
description: Corpus fuzzing — OSS-Fuzz, cargo-fuzz and AFL++
---

# uos-fuzz-corpus

## Activation

`go UOS uos-fuzz-corpus` or use this skill directly in U-ARCH/UOS work.

## Responsibility

OSS-Fuzz, cargo-fuzz and AFL++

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
