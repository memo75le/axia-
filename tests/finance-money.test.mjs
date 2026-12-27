import test from "node:test";
import assert from "node:assert/strict";
import {createMoney} from "../src/backend/finance/money.js";

test("creates exact positive minor-unit money", () => {
  assert.deepEqual(createMoney({amountMinor: 1250, currency: "XAF"}), {amountMinor: 1250, currency: "XAF"});
});

test("rejects zero, negative, fractional, unsafe and non-number amounts", () => {
  for (const amountMinor of [0, -1, 1.5, Number.MAX_SAFE_INTEGER + 1, NaN, "100"]) {
    assert.throws(() => createMoney({amountMinor, currency: "XAF"}));
  }
});

test("rejects malformed currency codes", () => {
  for (const currency of ["xaf", "XAF ", "US", "USDD", "", null]) {
    assert.throws(() => createMoney({amountMinor: 100, currency}));
  }
});

test("returns an immutable money value", () => {
  const money = createMoney({amountMinor: 1, currency: "EUR"});
  assert.equal(Object.isFrozen(money), true);
});
