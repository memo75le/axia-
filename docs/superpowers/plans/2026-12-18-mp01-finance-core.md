# MP01 Finance Core Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver a tested, dependency-free MP01 accounting domain core with exact money, account definitions, balanced journal entries and idempotent append-only journal behavior.

**Architecture:** Pure ES modules under `src/backend/finance/`; no HTTP, persistence or external provider. Tests define behavior first, then the implementation adds only the minimum domain functions.

**Tech Stack:** Node.js 20+, ES modules, `node:test`, `node:assert/strict`.

**Spec:** `docs/superpowers/specs/2026-12-18-mp01-finance-core-design.md`

## Global Constraints
- No UI, no API routes, no external dependencies.
- Monetary values are positive safe integers in minor units with an explicit ISO-style three-letter currency code.
- Every journal entry has at least two postings, one currency, and equal debit/credit totals.
- Journal appends are immutable and reject duplicate entry IDs and idempotency keys.
- No real financial operation or durable storage is enabled.

## Review Focus
- Unsafe integer / floating-point amount — reject.
- Empty, malformed or mixed currency — reject.
- Unbalanced or single-line entry — reject.
- Duplicate ID or idempotency key — reject without mutating journal.
- Unknown account / currency mismatch during balance calculation — reject.
- Caller mutation of input or returned data — prevent with defensive copies and freezing.

---

### Task 1: Money and account primitives

**Files:**
- Create: `src/backend/finance/money.js`
- Create: `src/backend/finance/accounts.js`
- Test: `tests/finance-money.test.mjs`
- Test: `tests/finance-accounts.test.mjs`

**Interfaces:**
- `createMoney({amountMinor, currency})` returns a frozen validated money value.
- `createAccount({id, currency, normalSide})` returns a frozen account definition.
- `normalSide` is `debit` or `credit`.

- [ ] Write failing tests for safe integer amounts, currency syntax, zero/negative amounts, account IDs and normal side.
- [ ] Run the targeted tests and confirm failure because modules are absent.
- [ ] Implement the two pure constructors.
- [ ] Run targeted tests and the full `npm test` suite.

### Task 2: Balanced journal entries and append-only journal

**Files:**
- Create: `src/backend/finance/ledger.js`
- Test: `tests/finance-ledger.test.mjs`

**Interfaces:**
- `createLedgerEntry({id, idempotencyKey, description, createdAt, postings})` validates and freezes an entry.
- Posting shape: `{accountId, direction, amountMinor, currency}`.
- `appendLedgerEntry(journal, entry)` returns a new frozen journal; never mutates the input.
- `calculateAccountBalance(journal, account, accountId)` returns the signed balance in minor units according to the account's normal side.

- [ ] Write failing tests for balanced/unbalanced entries, posting count, positive safe amounts, one currency, identifiers, duplicate ID/key, immutability and balance.
- [ ] Run targeted tests and confirm failure.
- [ ] Implement validation, append-only append and balance calculation.
- [ ] Run targeted tests and full `npm test`.

### Task 3: Project verification and technical documentation

**Files:**
- Create: `docs/MP01-FINANCE-CORE.md`
- Modify: `package.json`

- [ ] Add `check:finance` to run all finance tests.
- [ ] Document interfaces, invariants, limits and missing source material.
- [ ] Run `npm run check`, `npm run check:backend`, `npm run check:platforms`, `npm run check:policy`, `npm run check:finance` and `npm test`.
- [ ] Record exact results; do not claim success without observed CI or local execution output.

## Completion boundary
This plan delivers a tested domain core, not a complete production banking platform. Persistence, approved chart of accounts, original API contracts, identity integration, compliance, reconciliation and operational controls remain separate work.

### Extensions réalisées pendant l'implémentation
- Le manifeste des 31 routes du backend FastAPI original a été ajouté à `src/backend/finance/legacy-route-manifest.js`, avec les six références Mobile Money. Toutes restent `legacy-prototype` et désactivées.
- Le portefeuille `src/backend/finance/wallet.js` relie un propriétaire et une devise à un compte du grand livre et calcule le solde depuis les écritures.
- Tests supplémentaires : `tests/finance-legacy-routes.test.mjs` et `tests/finance-wallet.test.mjs`.
