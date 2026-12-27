import {calculateAccountBalance} from "./ledger.js";

const IDENTIFIER_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/;
const ACCOUNT_ID_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$/;
const CURRENCY_PATTERN = /^[A-Z]{3}$/;

export function createWallet({id, ownerId, accountId, currency} = {}) {
  if (typeof id !== "string" || !IDENTIFIER_PATTERN.test(id)) {
    throw new TypeError("Wallet id must be a safe non-empty identifier.");
  }
  if (typeof ownerId !== "string" || !IDENTIFIER_PATTERN.test(ownerId)) {
    throw new TypeError("Wallet ownerId must be a safe non-empty identifier.");
  }
  if (typeof accountId !== "string" || !ACCOUNT_ID_PATTERN.test(accountId)) {
    throw new TypeError("Wallet accountId is invalid.");
  }
  if (typeof currency !== "string" || !CURRENCY_PATTERN.test(currency)) {
    throw new TypeError("Wallet currency must be a three-letter uppercase code.");
  }
  return Object.freeze({id, ownerId, accountId, currency});
}

export function readWalletBalance(walletInput, account, journal) {
  const wallet = createWallet(walletInput);
  if (!account || account.id !== wallet.accountId || account.currency !== wallet.currency) {
    throw new RangeError("Wallet and ledger account references do not match.");
  }
  const balanceMinor = calculateAccountBalance(journal, account, wallet.accountId);
  if (!Number.isSafeInteger(balanceMinor)) throw new RangeError("Wallet balance exceeds safe integer range.");
  return Object.freeze({walletId: wallet.id, currency: wallet.currency, balanceMinor});
}
