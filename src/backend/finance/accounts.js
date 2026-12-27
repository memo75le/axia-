const ACCOUNT_ID_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$/;
const CURRENCY_PATTERN = /^[A-Z]{3}$/;

export function createAccount({id, currency, normalSide} = {}) {
  if (typeof id !== "string" || !ACCOUNT_ID_PATTERN.test(id)) {
    throw new TypeError("Account id must be 1-64 safe identifier characters.");
  }
  if (typeof currency !== "string" || !CURRENCY_PATTERN.test(currency)) {
    throw new TypeError("Account currency must be a three-letter uppercase currency code.");
  }
  if (normalSide !== "debit" && normalSide !== "credit") {
    throw new TypeError("Account normalSide must be debit or credit.");
  }
  return Object.freeze({id, currency, normalSide});
}
