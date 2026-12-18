import test from "node:test";
import assert from "node:assert/strict";
import {createAccount} from "../src/backend/finance/accounts.js";
import {createLedgerEntry, calculateAccountBalance} from "../src/backend/finance/ledger.js";
import {postWalletTransfer} from "../src/backend/finance/transfers.js";

const accounts = [
  createAccount({id: "cash-xaf", currency: "XAF", normalSide: "debit"}),
  createAccount({id: "wallet-a", currency: "XAF", normalSide: "credit"}),
  createAccount({id: "wallet-b", currency: "XAF", normalSide: "credit"}),
  createAccount({id: "wallet-eur", currency: "EUR", normalSide: "credit"})
];
const openingEntry = createLedgerEntry({
  id: "opening-001",
  idempotencyKey: "opening-request-001",
  description: "Opening wallet funding",
  createdAt: "2026-12-18T10:00:00.000Z",
  postings: [
    {accountId: "cash-xaf", direction: "debit", amountMinor: 10000, currency: "XAF"},
    {accountId: "wallet-a", direction: "credit", amountMinor: 10000, currency: "XAF"}
  ]
});
const journal = [openingEntry];
const command = {
  journal,
  accounts,
  id: "transfer-001",
  idempotencyKey: "transfer-request-001",
  createdAt: "2026-12-18T10:05:00.000Z",
  fromAccountId: "wallet-a",
  toAccountId: "wallet-b",
  amountMinor: 3000,
  currency: "XAF"
};

test("posts wallet transfer as balanced double-entry and updates derived balances", () => {
  const result = postWalletTransfer(command);
  assert.equal(result.replayed, false);
  assert.equal(result.journal.length, 2);
  assert.equal(result.entry.postings[0].direction, "debit");
  assert.equal(result.entry.postings[1].direction, "credit");
  assert.equal(calculateAccountBalance(result.journal, accounts[1], "wallet-a"), 7000);
  assert.equal(calculateAccountBalance(result.journal, accounts[2], "wallet-b"), 3000);
  assert.equal(calculateAccountBalance(journal, accounts[1], "wallet-a"), 10000);
});

test("rejects transfer when the source wallet has insufficient funds", () => {
  assert.throws(() => postWalletTransfer({...command, amountMinor: 10001}), /Insufficient/);
});

test("replays an identical idempotent transfer without appending a second entry", () => {
  const first = postWalletTransfer(command);
  const replay = postWalletTransfer({...command, journal: first.journal, id: "ignored-retry-id"});
  assert.equal(replay.replayed, true);
  assert.equal(replay.entry.id, "transfer-001");
  assert.equal(replay.journal.length, 2);
});

test("rejects reuse of an idempotency key for a different transfer", () => {
  const first = postWalletTransfer(command);
  assert.throws(() => postWalletTransfer({
    ...command,
    journal: first.journal,
    toAccountId: "wallet-eur",
    currency: "XAF"
  }));
});

test("rejects self-transfer", () => {
  assert.throws(() => postWalletTransfer({...command, toAccountId: "wallet-a"}), /itself/);
});

test("rejects unknown and cross-currency destination accounts", () => {
  assert.throws(() => postWalletTransfer({...command, toAccountId: "missing"}), /Unknown/);
  assert.throws(() => postWalletTransfer({...command, toAccountId: "wallet-eur", currency: "XAF"}), /currency/);
});

test("rejects non-credit-normal accounts for wallet transfers", () => {
  const debitAccounts = [...accounts, createAccount({id: "expense", currency: "XAF", normalSide: "debit"})];
  assert.throws(() => postWalletTransfer({...command, accounts: debitAccounts, toAccountId: "expense"}), /credit-normal/);
});

test("rejects invalid amounts and corrupted source journals", () => {
  assert.throws(() => postWalletTransfer({...command, amountMinor: 0}));
  assert.throws(() => postWalletTransfer({...command, journal: [{id: "corrupt"}]}));
});

test("rejects a reused journal entry ID with a new idempotency key", () => {
  const first = postWalletTransfer(command);
  assert.throws(() => postWalletTransfer({
    ...command,
    journal: first.journal,
    idempotencyKey: "transfer-request-002"
  }), /Duplicate journal entry id/);
});
