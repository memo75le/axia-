const CURRENCY_PATTERN = /^[A-Z]{3}$/;

export function createMoney({amountMinor, currency} = {}) {
  if (!Number.isSafeInteger(amountMinor) || amountMinor <= 0) {
    throw new TypeError("amountMinor must be a positive safe integer.");
  }
  if (typeof currency !== "string" || !CURRENCY_PATTERN.test(currency)) {
    throw new TypeError("currency must be a three-letter uppercase currency code.");
  }
  return Object.freeze({amountMinor, currency});
}
