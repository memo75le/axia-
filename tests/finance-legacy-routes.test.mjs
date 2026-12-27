import test from "node:test";
import assert from "node:assert/strict";
import {legacyFinanceRoutes, validateLegacyFinanceRoutes, legacyMobileMoneyProviders} from "../src/backend/finance/legacy-route-manifest.js";

test("preserves all 31 original KIMIA AXIA API route declarations", () => {
  const result = validateLegacyFinanceRoutes();
  assert.equal(result.valid, true, result.errors.join("\n"));
  assert.equal(legacyFinanceRoutes.length, 31);
});

test("contains no duplicate method and path pairs", () => {
  const keys = legacyFinanceRoutes.map((route) => `${route.method} ${route.path}`);
  assert.equal(new Set(keys).size, keys.length);
});

test("marks every inherited route as legacy and not production enabled", () => {
  for (const route of legacyFinanceRoutes) {
    assert.equal(route.sourceStatus, "legacy-prototype");
    assert.equal(route.productionEnabled, false);
  }
});

test("preserves six named Mobile Money provider references without activating them", () => {
  assert.deepEqual(legacyMobileMoneyProviders.map((provider) => provider.id), [
    "mtn", "wave", "orange", "moov", "wizall", "uba"
  ]);
  assert.ok(legacyMobileMoneyProviders.every((provider) => provider.integrationEnabled === false));
});
