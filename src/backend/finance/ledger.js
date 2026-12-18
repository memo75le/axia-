const IDENTIFIER_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/;
const ACCOUNT_ID_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$/;
const CURRENCY_PATTERN = /^[A-Z]{3}$/;
const DIRECTIONS = new Set(["debit", "credit"]);

function requireIdentifier(value, label) {
  if (typeof value !== "string" || !IDENTIFIER_PATTERN.test(value)) {
    throw new TypeError(`${label} must be a safe non-empty identifier.`);
  }
}

function safeAdd(total, amount) {
  const next = total + amount;
  if (!Number.isSafeInteger(next)) throw new RangeError("Journal total exceeds safe integer range.");
  return next;
}

export function createLedgerEntry({id, idempotencyKey, description, createdAt, postings} = {}) {
  requireIdentifier(id, "id");
  requireIdentifier(idempotencyKey, "idempotencyKey");
  if (typeof description !== "string" || !description.trim() || description.trim().length > 500) {
    throw new TypeError("description must contain 1-500 non-whitespace characters.");
  }
  if (typeof createdAt !== "string" || !Number.isFinite(Date.parse(createdAt))) {
    throw new TypeError("createdAt must be a valid date-time string.");
  }
  if (!Array.isArray(postings) || postings.length < 2) {
    throw new TypeError("A journal entry requires at least two postings.");
  }

  let currency;
  let debits = 0;
  let credits = 0;
  const safePostings = postings.map((posting, index) => {
    if (!posting || typeof posting !== "object") throw new TypeError(`Posting ${index} is invalid.`);
    if (typeof posting.accountId !== "string" || !ACCOUNT_ID_PATTERN.test(posting.accountId)) {
      throw new TypeError(`Posting ${index} has an invalid accountId.`);
    }
    if (!DIRECTIONS.has(posting.direction)) throw new TypeError(`Posting ${index} has an invalid direction.`);
    if (!Number.isSafeInteger(posting.amountMinor) || posting.amountMinor <= 0) {
      throw new TypeError(`Posting ${index} amountMinor must be a positive safe integer.`);
    }
    if (typeof posting.currency !== "string" || !CURRENCY_PATTERN.test(posting.currency)) {
      throw new TypeError(`Posting ${index} currency is invalid.`);
    }
    currency ??= posting.currency;
    if (posting.currency !== currency) throw new TypeError("All postings in an entry must use the same currency.");
    if (posting.direction === "debit") debits = safeAdd(debits, posting.amountMinor);
    else credits = safeAdd(credits, posting.amountMinor);
    return Object.freeze({
      accountId: posting.accountId,
      direction: posting.direction,
      amountMinor: posting.amountMinor,
      currency: posting.currency
    });
  });

  if (debits === 0 || credits === 0 || debits !== credits) {
    throw new RangeError("Journal entry must have equal, non-zero debit and credit totals.");
  }

  return Object.freeze({
    id,
    idempotencyKey,
    description: description.trim(),
    createdAt: new Date(createdAt).toISOString(),
    currency,
    postings: Object.freeze(safePostings),
    debitTotalMinor: debits,
    creditTotalMinor: credits
  });
}

export function appendLedgerEntry(journal, entry) {
  if (!Array.isArray(journal)) {
    throw new TypeError("Journal must be an array.");
  }
  if (!entry || typeof entry !== "object") {
    throw new TypeError("A ledger entry is required.");
  }
  const safeJournal = journal.map((existing) => createLedgerEntry(existing));
  const ids = safeJournal.map((existing) => existing.id);
  const keys = safeJournal.map((existing) => existing.idempotencyKey);
  if (new Set(ids).size !== ids.length) throw new Error("Journal contains duplicate entry IDs.");
  if (new Set(keys).size !== keys.length) throw new Error("Journal contains duplicate idempotency keys.");

  const safeEntry = createLedgerEntry(entry);
  if (ids.includes(safeEntry.id)) throw new Error("Duplicate journal entry id.");
  if (keys.includes(safeEntry.idempotencyKey)) throw new Error("Duplicate idempotency key.");
  return Object.freeze([...safeJournal, safeEntry]);
}

export function calculateAccountBalance(journal, account, accountId) {
  if (!Array.isArray(journal) || !account || typeof account !== "object") {
    throw new TypeError("A journal and account definition are required.");
  }
  if (typeof account.id !== "string" || typeof account.currency !== "string" ||
      (account.normalSide !== "debit" && account.normalSide !== "credit") ||
      accountId !== account.id) {
    throw new TypeError("Account identity or definition is invalid.");
  }

  let debits = 0;
  let credits = 0;
  for (const entry of journal) {
    if (!entry || !Array.isArray(entry.postings)) throw new TypeError("Journal contains an invalid entry.");
    for (const posting of entry.postings) {
      if (posting.accountId !== accountId) continue;
      if (posting.currency !== account.currency) throw new RangeError("Account and posting currencies do not match.");
      if (posting.direction === "debit") debits = safeAdd(debits, posting.amountMinor);
      else if (posting.direction === "credit") credits = safeAdd(credits, posting.amountMinor);
      else throw new TypeError("Journal contains an invalid posting direction.");
    }
  }
  return account.normalSide === "debit" ? debits - credits : credits - debits;
}
