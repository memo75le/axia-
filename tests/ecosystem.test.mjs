import test from "node:test";
import assert from "node:assert/strict";
import {platformSuites,domains,financeModules,sharedServices} from "../src/ecosystem.js";

test("the consolidated ecosystem contains 14 suites and preserves 20 original domains",()=>{
  assert.equal(platformSuites.length,14);
  assert.equal(domains.length,20);
  assert.equal(new Set(domains.map(d=>d.id)).size,20);
});

test("every original domain belongs to exactly one suite",()=>{
  for(const domain of domains){
    const matches=platformSuites.filter(s=>s.domains.includes(domain.id));
    assert.equal(matches.length,1,domain.id+" must belong to one suite");
  }
  const assigned=platformSuites.flatMap(s=>s.domains);
  assert.equal(assigned.length,20);
});

test("Finance preserves the eight documented sub-platforms",()=>{
  assert.deepEqual(financeModules.map(m=>m.name),["Banque","Marchés","Crédit","Investissement","Crypto","Fintech","Comptabilité","Économie"]);
});

test("shared services are present and uniquely named",()=>{
  assert.ok(sharedServices.length>=8);
  assert.equal(new Set(sharedServices.map(s=>s[0])).size,sharedServices.length);
});
