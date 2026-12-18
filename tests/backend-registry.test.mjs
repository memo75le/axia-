import test from "node:test";
import assert from "node:assert/strict";
import {platformRegistry, backendSharedServices, paymentAuthority, registryInvariants, validatePlatformRegistry} from "../src/backend/platform-registry.js";

test("backend registry validates all canonical platform invariants", () => {
  const result = validatePlatformRegistry();
  assert.equal(result.valid, true, result.errors.join("\n"));
  assert.equal(platformRegistry.length, 20);
  assert.equal(new Set(platformRegistry.map((item) => item.code)).size, 20);
});

test("only MP01, MP14 and MP16 are marked in development", () => {
  const development = platformRegistry.filter((item) => item.status === "development").map((item) => item.code).sort();
  assert.deepEqual(development, ["MP01", "MP14", "MP16"]);
  assert.equal(platformRegistry.filter((item) => item.status === "planned").length, 17);
});

test("every platform belongs to exactly one canonical suite", () => {
  for (const platform of platformRegistry) {
    assert.ok(platform.suiteId, platform.code);
  }
  assert.equal(registryInvariants.suiteCount, 4);
});

test("eight shared services are catalogued", () => {
  assert.equal(backendSharedServices.length, 8);
  assert.equal(new Set(backendSharedServices.map((service) => service.name)).size, 8);
});

test("AXIA Finance remains the only payment authority and live operations stay disabled", () => {
  assert.equal(paymentAuthority.owner, "MP01");
  assert.equal(paymentAuthority.systemOfRecord, "AXIA Finance");
  assert.equal(paymentAuthority.productionEnabled, false);
  assert.equal(paymentAuthority.liveProviders, 0);
});
