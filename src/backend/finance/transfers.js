import {createAccount} from "./accounts.js";
import {createLedgerEntry, appendLedgerEntry, calculateAccountBalance, validateJournalAgainstAccounts} from "./ledger.js";
import {createMoney} from "./money.js";

function findAccount(accounts, accountId) {
  const account = accounts.find((item) => item.id === accountId);
  if (!account) throw new Error(`Unknown transfer account: ${accountId}.`);
  return createAccount(account);
}

function sameTransfer(entry, fromAccountId, toAccountId, amountMinor, currency) {
  if (entry.currency !== currency || entry.postings.length !== 2) return false;
  const debit = entry.postings.find((posting) => posting.direction === "debit");
  const credit = entry.postings.find((posting) => posting.direction === "credit");
  return debit?.accountId === fromAccountId &&
    credit?.accountId === toAccountId &&
    debit.amountMinor === amountMinor &&
    credit.amountMinor === amountMinor &&
    debit.currency === currency &&
    credit.currency === currency;
}

/**
 * Posts an internal wallet-to-wallet transfer as one balanced double-entry
 * journal record. This is a pure domain operation: callers must authorize
 * ownership and persist the returned journal transactionally.
 */
export function postWalletTransfer({
  journal,
  accounts,
  id,
  idempotencyKey,
  createdAt,
  fromAccountId,
  toAccountId,
  amountMinor,
  currency,
  description = "Internal wallet transfer"
} = {}) {
  if (!Array.isArray(journal) || !Array.isArray(accounts)) {
    throw new TypeError("journal and accounts must be arrays.");
  }
  createMoney({amountMinor, currency});
  if (typeof fromAccountId !== "string" || typeof toAccountId !== "string" ||
      !fromAccountId || !toAccountId) {
    throw new TypeError("Both transfer account IDs are required.");
  }
  if (fromAccountId === toAccountId) {
    throw new Error("A wallet cannot transfer funds to itself.");
  }

  const validation = validateJournalAgainstAccounts(journal, accounts);
  if (!validation.valid) {
    throw new Error(`Cannot transfer against an invalid journal: ${validation.errors.join(" ")}`);
  }

  const source = findAccount(accounts, fromAccountId);
  const destination = findAccount(accounts, toAccountId);
  if (source.currency !== currency || destination.currency !== currency) {
    throw new RangeError("Both wallet accounts must use the transfer currency.");
  }
  if (source.normalSide !== "credit" || destination.normalSide !== "credit") {
    throw new Error("Wallet transfer accounts must be credit-normal liability accounts.");
  }

  const entry = createLedgerEntry({
    id,
    idempotencyKey,
    description,
    createdAt,
    postings: [
      {accountId: fromAccountId, direction: "debit", amountMinor, currency},
      {accountId: toAccountId, direction: "credit", amountMinor, currency}
    ]
  });

  const prior = journal.find((existing) => existing.idempotencyKey === entry.idempotencyKey);
  if (prior) {
    if (!sameTransfer(prior, fromAccountId, toAccountId, amountMinor, currency)) {
      throw new Error("Idempotency key was already used for a different transfer.");
    }
    return Object.freeze({journal, entry: prior, replayed: true});
  }

  const availableMinor = calculateAccountBalance(journal, source, fromAccountId);
  if (availableMinor < amountMinor) {
    throw new RangeError("Insufficient wallet funds.");
  }

  const nextJournal = appendLedgerEntry(journal, entry);
  const nextValidation = validateJournalAgainstAccounts(nextJournal, accounts);
  if (!nextValidation.valid) {
    throw new Error(`Transfer journal validation failed: ${nextValidation.errors.join(" ")}`);
  }

  return Object.freeze({journal: nextJournal, entry, replayed: false});
}
