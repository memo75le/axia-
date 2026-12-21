import test from "node:test";
import assert from "node:assert/strict";
import { MICROSERVICE_CATALOGUE, getMicroservice, validateMicroserviceCatalogue } from "../src/services/microservices.js";

test("imports all 35 microservices from the Excel microservice sheet", () => {
  assert.equal(MICROSERVICE_CATALOGUE.length, 35);
  assert.equal(getMicroservice("document-service").catalogueRows, 38);
  assert.equal(getMicroservice("mobilemoney-adapter").catalogueRows, 214);
});

test("microservice row totals reconcile to all 2,000 catalogue lines", () => {
  assert.equal(MICROSERVICE_CATALOGUE.reduce((sum, item) => sum + item.catalogueRows, 0), 2000);
  assert.deepEqual(validateMicroserviceCatalogue(), { valid: true, errors: [] });
});

test("microservices are catalogue definitions, not falsely marked deployed", () => {
  assert.ok(MICROSERVICE_CATALOGUE.every((item) => item.deploymentStatus === "not_implemented"));
});
