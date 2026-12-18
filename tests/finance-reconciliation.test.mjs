import test from "node:test";
import assert from "node:assert/strict";
import {createAccount} from "../src/backend/finance/accounts.js";
import {createLedgerEntry} from "../src/backend/finance/ledger.js";
import {buildTrialBalance} from "../src/backend/finance/reconciliation.js";

const accounts = [
  createAccount({id: "1000", currency: "XAF", normalSide: "debit"}),
  createAccount({id: "3000", currency: "XAF", normalSide: "credit"}),
  createAccount({id: "4000", currency: "EUR", normalSide: "credit"})
];

const journal = [createLedgerEntry({
  id: "entry-1",
  idempotencyKey: "request-1",
  description: "Capital initial",
  createdAt: "2026-12-18T10:00:00.000Z",
  postings: [
    {accountId: "1000", direction: "debit", amountMinor: 50000, currency: "XAF"},
    {accountId: "3000", direction: "credit", amountMinor: 50000, currency: "XAF"}
  ]
})];

test("builds a balanced trial balance by currency and account", () => {
  const report = buildTrialBalance({accounts, journal});
  assert.equal(report.valid, true);
  assert.equal(report.balanced, true);
  assert.deepEqual(report.currencyTotals, [
    {currency: "XAF", debitsMinor: 50000, creditsMinor: 50000, differenceMinor: 0, balanced: true}
  ]);
  assert.equal(report.accountRows.find((row) => row.accountId === "1000").balanceMinor, 50000);
  assert.equal(report.accountRows.find((row) => row.accountId === "3000").balanceMinor, 50000);
  assert.equal(report.accountRows.find((row) => row.accountId === "4000").balanceMinor, 0);
  assert.equal(Object.isFrozen(report.accountRows), true);
});

test("does not combine currencies and keeps deterministic ordering", () => {
  const eurEntry = createLedgerEntry({
    id: "entry-2",
    idempotencyKey: "request-2",
    description: "EUR capital",
    createdAt: "2026-12-18T10:01:00.000Z",
    postings: [
      {accountId: "4000", direction: "credit", amountMinor: 1200, currency: "EUR"},
      {accountId: "4000", direction: "debit", amountMinor: 1200, currency: "EUR"}
    ]
  });
  const report = buildTrialBalance({accounts, journal: [...journal, eurEntry]});
  assert.deepEqual(report.currencyTotals.map((row) => row.currency), ["EUR", "XAF"]);
  assert.equal(report.balanced, true);
});

test("rejects unknown accounts and currency mismatches before calculating", () => {
  assert.throws(() => buildTrialBalance({
    accounts: [accounts[0]],
    journal
  }), /Unknown account|Currency mismatch/);
});

test("rejects malformed input collections", () => {
  assert.throws(() => buildTrialBalance({accounts: null, journal: []}));
});

test("does not mutate source accounts or journal", () => {
  const before = structuredClone(journal);
  buildTrialBalance({accounts, journal});
  assert.deepEqual(journal, before);
});

test("rejects account aggregation overflow across individually valid entries", () => {
  const max = Number.MAX_SAFE_INTEGER;
  const first = createLedgerEntry({
    id: "entry-overflow-1",
    idempotencyKey: "request-overflow-1",
    description: "Large debit one",
    createdAt: "2026-12-18T10:02:00.000Z",
    postings: [
      {accountId: "1000", direction: "debit", amountMinor: max, currency: "XAF"},
      {accountId: "3000", direction: "credit", amountMinor: max, currency: "XAF"}
    ]
  });
  const second = createLedgerEntry({
    id: "entry-overflow-2",
    idempotencyKey: "request-overflow-2",
    description: "Large debit two",
    createdAt: "2026-12-18T10:03:00.000Z",
    postings: [
      {accountId: "1000", direction: "debit", amountMinor: 1, currency: "XAF"},
      {accountId: "3000", direction: "credit", amountMinor: 1, currency: "XAF"}
    ]
  });
  assert.throws(() => buildTrialBalance({accounts, journal: [first, second]}), /safe integer range/);
});
