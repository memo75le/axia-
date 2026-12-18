import test from "node:test";
import assert from "node:assert/strict";
import {domains, platformSuites, sharedServices} from "../src/ecosystem.js";

test("AXIA has exactly four suites and twenty megahubs", () => {
  assert.equal(platformSuites.length, 4);
  assert.equal(domains.length, 20);
  assert.equal(new Set(domains.map((domain) => domain.id)).size, 20);
});

test("every AXIA megahub has exactly one suite owner", () => {
  for (const domain of domains) {
    const owners = platformSuites.filter((suite) => suite.domains.includes(domain.id));
    assert.equal(owners.length, 1, `${domain.id} must have exactly one owner`);
  }
});

test("shared services are declared and strict PS independence remains false", () => {
  assert.ok(sharedServices.length >= 8);
  assert.ok(platformSuites.every((suite) =>
    Array.isArray(suite.connections) && suite.connections.length > 0
  ));
});
