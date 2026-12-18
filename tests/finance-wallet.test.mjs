import test from "node:test";
import assert from "node:assert/strict";
import {createWallet, readWalletBalance} from "../src/backend/finance/wallet.js";
import {createAccount} from "../src/backend/finance/accounts.js";
import {createLedgerEntry} from "../src/backend/finance/ledger.js";

const wallet = createWallet({id: "wallet-01", ownerId: "user-01", accountId: "1000", currency: "XAF"});
const account = createAccount({id: "1000", currency: "XAF", normalSide: "debit"});
const journal = [createLedgerEntry({
  id: "journal-01",
  idempotencyKey: "request-01",
  description: "Wallet funding ledger test",
  createdAt: "2026-12-18T10:00:00.000Z",
  postings: [
    {accountId: "1000", direction: "debit", amountMinor: 25000, currency: "XAF"},
    {accountId: "3000", direction: "credit", amountMinor: 25000, currency: "XAF"}
  ]
})];

test("creates a wallet with explicit owner, account and currency references", () => {
  assert.deepEqual(wallet, {id: "wallet-01", ownerId: "user-01", accountId: "1000", currency: "XAF"});
  assert.equal(Object.isFrozen(wallet), true);
});

test("rejects malformed wallet identifiers and currencies", () => {
  assert.throws(() => createWallet({id: "", ownerId: "user-01", accountId: "1000", currency: "XAF"}));
  assert.throws(() => createWallet({id: "wallet-01", ownerId: "", accountId: "1000", currency: "XAF"}));
  assert.throws(() => createWallet({id: "wallet-01", ownerId: "user-01", accountId: "1000", currency: "xaf"}));
});

test("reads wallet balance from the ledger, not from a client-provided balance", () => {
  assert.deepEqual(readWalletBalance(wallet, account, journal), {
    walletId: "wallet-01", currency: "XAF", balanceMinor: 25000
  });
});

test("rejects wallet/account identity or currency mismatches", () => {
  const wrongAccount = createAccount({id: "2000", currency: "XAF", normalSide: "debit"});
  assert.throws(() => readWalletBalance(wallet, wrongAccount, journal));
  const wrongCurrency = createAccount({id: "1000", currency: "EUR", normalSide: "debit"});
  assert.throws(() => readWalletBalance(wallet, wrongCurrency, journal));
});
