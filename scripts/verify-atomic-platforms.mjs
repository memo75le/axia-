import assert from "node:assert/strict";
import {domains, platformSuites, sharedServices} from "../src/ecosystem.js";

const MEGAHUB_COUNT = 20;
const SUITE_COUNT = 4;

assert.equal(platformSuites.length, SUITE_COUNT);
assert.equal(domains.length, MEGAHUB_COUNT);
assert.equal(new Set(domains.map(({id}) => id)).size, MEGAHUB_COUNT);

const ownedBySuite = new Map();
for (const domain of domains) {
  const owners = platformSuites.filter(({domains: ids}) => ids.includes(domain.id));
  assert.equal(owners.length, 1, `${domain.id} must have exactly one owner`);
  ownedBySuite.set(domain.id, owners[0].id);
}

const sharedConnectionDeclarations = platformSuites.flatMap((suite) =>
  (suite.connections ?? [])
    .map((connection) => ({suite: suite.id, connection}))
);

const result = {
  megahubCount: domains.length,
  suiteCount: platformSuites.length,
  uniqueMegahubIds: new Set(domains.map(({id}) => id)).size,
  singleOwnerViolationCount:
    domains.filter((domain) =>
      platformSuites.filter(({domains: ids}) => ids.includes(domain.id)).length !== 1
    ).length,
  sharedServiceCount: sharedServices.length,
  sharedConnectionDeclarationCount: sharedConnectionDeclarations.length,
  strictPSIndependent: false,
  publicApiDeclared: false,
  productionPaymentsEnabled: false,
};

assert.equal(result.singleOwnerViolationCount, 0);
assert.equal(result.strictPSIndependent, false);

console.log(JSON.stringify(result, null, 2));
