import test from "node:test";
import assert from "node:assert/strict";
import {createAccount} from "../src/backend/finance/accounts.js";
import {createLedgerEntry, appendLedgerEntry, calculateAccountBalance, validateJournalAgainstAccounts} from "../src/backend/finance/ledger.js";

const account = createAccount({id: "1000", currency: "XAF", normalSide: "debit"});
const entryInput = {
  id: "journal-001",
  idempotencyKey: "request-001",
  description: "Capital initial",
  createdAt: "2026-12-18T10:00:00.000Z",
  postings: [
    {accountId: "1000", direction: "debit", amountMinor: 50000, currency: "XAF"},
    {accountId: "3000", direction: "credit", amountMinor: 50000, currency: "XAF"}
  ]
};

test("creates a balanced journal entry", () => {
  const entry = createLedgerEntry(entryInput);
  assert.equal(entry.postings.length, 2);
  assert.equal(Object.isFrozen(entry), true);
  assert.equal(Object.isFrozen(entry.postings), true);
});

test("rejects single-line, unbalanced, zero, malformed and mixed-currency entries", () => {
  const invalid = [
    {...entryInput, postings: [entryInput.postings[0]]},
    {...entryInput, postings: [entryInput.postings[0], {...entryInput.postings[1], amountMinor: 49999}]},
    {...entryInput, postings: [entryInput.postings[0], {...entryInput.postings[1], amountMinor: 0}]},
    {...entryInput, postings: [entryInput.postings[0], {...entryInput.postings[1], currency: "EUR"}]},
    {...entryInput, postings: [entryInput.postings[0], {...entryInput.postings[1], direction: "sideways"}]}
  ];
  for (const input of invalid) assert.throws(() => createLedgerEntry(input));
});

test("rejects malformed identifiers, descriptions and timestamps", () => {
  for (const patch of [{id: ""}, {idempotencyKey: ""}, {description: ""}, {createdAt: "yesterday"}]) {
    assert.throws(() => createLedgerEntry({...entryInput, ...patch}));
  }
});

test("appends immutably and rejects duplicate entry IDs and idempotency keys", () => {
  const entry = createLedgerEntry(entryInput);
  const journal = appendLedgerEntry([], entry);
  assert.equal(journal.length, 1);
  assert.equal(Object.isFrozen(journal), true);
  assert.throws(() => appendLedgerEntry(journal, entry));
  assert.throws(() => appendLedgerEntry(journal, createLedgerEntry({...entryInput, id: "journal-002"})));
  assert.equal(journal.length, 1);
});

test("calculates debit-normal account balance", () => {
  const journal = [createLedgerEntry(entryInput)];
  assert.equal(calculateAccountBalance(journal, account, "1000"), 50000);
});

test("calculates credit-normal account balance", () => {
  const creditAccount = createAccount({id: "3000", currency: "XAF", normalSide: "credit"});
  const journal = [createLedgerEntry(entryInput)];
  assert.equal(calculateAccountBalance(journal, creditAccount, "3000"), 50000);
});

test("rejects account currency mismatch during balance calculation", () => {
  const eurAccount = createAccount({id: "1000", currency: "EUR", normalSide: "debit"});
  assert.throws(() => calculateAccountBalance([createLedgerEntry(entryInput)], eurAccount, "1000"));
});

test("does not retain mutable caller posting objects", () => {
  const input = structuredClone(entryInput);
  const entry = createLedgerEntry(input);
  input.postings[0].amountMinor = 1;
  assert.equal(entry.postings[0].amountMinor, 50000);
});

test("rejects forged frozen entries instead of trusting Object.freeze alone", () => {
  assert.throws(() => appendLedgerEntry([], Object.freeze({id: "fake", idempotencyKey: "fake"})));
});

test("rejects malformed journal inputs", () => {
  assert.throws(() => appendLedgerEntry(null, createLedgerEntry(entryInput)));
});

test("revalidates frozen entries before adding them to the journal", () => {
  const forged = Object.freeze({
    id: "journal-forged",
    idempotencyKey: "request-forged",
    description: "Forged",
    createdAt: "2026-12-18T10:00:00.000Z",
    postings: Object.freeze([
      Object.freeze({accountId: "1000", direction: "debit", amountMinor: -5, currency: "XAF"}),
      Object.freeze({accountId: "3000", direction: "credit", amountMinor: -5, currency: "XAF"})
    ])
  });
  assert.throws(() => appendLedgerEntry([], forged));
});

test("rejects malformed existing journal entries", () => {
  const entry = createLedgerEntry(entryInput);
  assert.throws(() => appendLedgerEntry([{id: "broken"}], entry));
});

test("balance calculation rejects corrupted journal postings", () => {
  const corrupted = [{
    id: "corrupted",
    idempotencyKey: "corrupted-request",
    description: "Corrupted entry",
    createdAt: "2026-12-18T10:00:00.000Z",
    postings: [
      {accountId: "1000", direction: "debit", amountMinor: -5, currency: "XAF"},
      {accountId: "3000", direction: "credit", amountMinor: -5, currency: "XAF"}
    ]
  }];
  assert.throws(() => calculateAccountBalance(corrupted, account, "1000"));
});

test("balance calculation validates the account definition", () => {
  const forgedAccount = Object.freeze({id: "invalid id", currency: "xaf", normalSide: "debit"});
  assert.throws(() => calculateAccountBalance([], forgedAccount, "invalid id"));
});


test("validates journal postings against the authoritative account catalogue", () => {
  const journal = [createLedgerEntry(entryInput)];
  const accounts = [
    createAccount({id: "1000", currency: "XAF", normalSide: "debit"}),
    createAccount({id: "3000", currency: "XAF", normalSide: "credit"})
  ];
  const report = validateJournalAgainstAccounts(journal, accounts);
  assert.equal(report.valid, true);
  assert.equal(report.entriesChecked, 1);
  assert.equal(report.accountsChecked, 2);
  assert.equal(Object.isFrozen(report), true);
});

test("reports unknown accounts and currency mismatches in the journal", () => {
  const journal = [createLedgerEntry(entryInput)];
  const report = validateJournalAgainstAccounts(journal, [
    createAccount({id: "1000", currency: "EUR", normalSide: "debit"})
  ]);
  assert.equal(report.valid, false);
  assert.equal(report.errors.length, 2);
});

test("rejects duplicate account definitions in the account catalogue", () => {
  const accountInput = {id: "1000", currency: "XAF", normalSide: "debit"};
  assert.throws(() => validateJournalAgainstAccounts([], [accountInput, accountInput]));
});
