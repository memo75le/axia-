import test from "node:test";
import assert from "node:assert/strict";
import { SERVICE_CATALOG, getService, getServicesByDomain, validateServiceCatalog } from "../src/services/catalog.js";

test("service catalog preserves the 22 named services in dossier section 2.3",()=>{
  assert.equal(SERVICE_CATALOG.length,22);
  assert.equal(SERVICE_CATALOG[0].id,"auth_service");
  assert.equal(SERVICE_CATALOG[9].id,"search_service");
  assert.equal(SERVICE_CATALOG[10].id,"ledger_service");
  assert.equal(SERVICE_CATALOG.at(-1).id,"tontine_service");
});

test("all source services remain explicitly unimplemented until verified",()=>{
  for(const service of SERVICE_CATALOG) {
    assert.equal(service.sourceDeclared,true);
    assert.equal(service.deploymentStatus,"not_implemented");
    assert.equal(service.apiContractStatus,"not_defined");
  }
});

test("finance and compliance services are discoverable by domain",()=>{
  assert.ok(getServicesByDomain("finance").some((service)=>service.id==="ledger_service"));
  assert.ok(getServicesByDomain("compliance").some((service)=>service.id==="kyc_service"));
  assert.equal(getService("payment_service").domain,"finance");
});

test("catalog validates stable service identifiers",()=>{
  assert.deepEqual(validateServiceCatalog(),{valid:true,errors:[]});
  const broken=validateServiceCatalog([{id:"bad id",name:"",domain:""}]);
  assert.equal(broken.valid,false);
  assert.equal(broken.errors.length,2);
});
