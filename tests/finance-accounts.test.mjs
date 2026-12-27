import test from "node:test";
import assert from "node:assert/strict";
import {createAccount} from "../src/backend/finance/accounts.js";

test("creates an account with an explicit normal side", () => {
  assert.deepEqual(createAccount({id: "1000", currency: "XAF", normalSide: "debit"}), {
    id: "1000", currency: "XAF", normalSide: "debit"
  });
});

test("rejects empty or malformed account identifiers", () => {
  for (const id of ["", " ", "a b", null, 100]) {
    assert.throws(() => createAccount({id, currency: "XAF", normalSide: "debit"}));
  }
});

test("rejects unsupported normal sides and malformed currencies", () => {
  assert.throws(() => createAccount({id: "1000", currency: "XAF", normalSide: "neutral"}));
  assert.throws(() => createAccount({id: "1000", currency: "xaf", normalSide: "debit"}));
});

test("returns an immutable account", () => {
  assert.equal(Object.isFrozen(createAccount({id: "1000", currency: "XAF", normalSide: "debit"})), true);
});
