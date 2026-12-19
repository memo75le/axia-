import {createAccount} from "./accounts.js";
import {createLedgerEntry, validateJournalAgainstAccounts} from "./ledger.js";

function addSafe(total, amount, label) {
  const next = total + amount;
  if (!Number.isSafeInteger(next)) {
    throw new RangeError(`${label} exceeds the safe integer range.`);
  }
  return next;
}

/**
 * Builds a deterministic, read-only trial balance from the account catalogue
 * and validated journal. Amounts stay in minor units; currencies are never
 * combined. This is a calculation/reporting primitive, not a persistence layer.
 */
export function buildTrialBalance({accounts, journal} = {}) {
  if (!Array.isArray(accounts) || !Array.isArray(journal)) {
    throw new TypeError("accounts and journal must be arrays.");
  }

  const safeAccounts = accounts.map((input) => createAccount(input));
  const validation = validateJournalAgainstAccounts(journal, safeAccounts);
  if (!validation.valid) {
    throw new Error(`Cannot build trial balance: ${validation.errors.join(" ")}`);
  }

  const rows = new Map(safeAccounts.map((account) => [
    account.id,
    {accountId: account.id, currency: account.currency, normalSide: account.normalSide, debitsMinor: 0, creditsMinor: 0}
  ]));
  const totals = new Map();

  for (const input of journal) {
    const entry = createLedgerEntry(input);
    let currencyTotal = totals.get(entry.currency);
    if (!currencyTotal) {
      currencyTotal = {currency: entry.currency, debitsMinor: 0, creditsMinor: 0};
      totals.set(entry.currency, currencyTotal);
    }

    for (const posting of entry.postings) {
      const row = rows.get(posting.accountId);
      if (posting.direction === "debit") {
        row.debitsMinor = addSafe(row.debitsMinor, posting.amountMinor, `Account ${row.accountId} debits`);
        currencyTotal.debitsMinor = addSafe(currencyTotal.debitsMinor, posting.amountMinor, `${entry.currency} debit total`);
      } else {
        row.creditsMinor = addSafe(row.creditsMinor, posting.amountMinor, `Account ${row.accountId} credits`);
        currencyTotal.creditsMinor = addSafe(currencyTotal.creditsMinor, posting.amountMinor, `${entry.currency} credit total`);
      }
    }
  }

  const accountRows = [...rows.values()]
    .sort((a, b) => a.accountId.localeCompare(b.accountId))
    .map((row) => Object.freeze({
      ...row,
      balanceMinor: row.normalSide === "debit"
        ? row.debitsMinor - row.creditsMinor
        : row.creditsMinor - row.debitsMinor
    }));

  const currencyTotals = [...totals.values()]
    .sort((a, b) => a.currency.localeCompare(b.currency))
    .map((total) => Object.freeze({
      ...total,
      differenceMinor: total.debitsMinor - total.creditsMinor,
      balanced: total.debitsMinor === total.creditsMinor
    }));

  return Object.freeze({
    valid: true,
    balanced: currencyTotals.every((total) => total.balanced),
    entriesChecked: journal.length,
    accountsChecked: safeAccounts.length,
    accountRows: Object.freeze(accountRows),
    currencyTotals: Object.freeze(currencyTotals)
  });
}
