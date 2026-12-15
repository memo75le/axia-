import test from "node:test";
import assert from "node:assert/strict";
import {
  SERVICE_CATALOGUE,
  getServiceById,
  getServicesByMicroservice,
  getServicesByApplication,
  getServicesByStatus,
  validateServiceCatalogue,
} from "../src/services/catalogue.js";

test("imports all 385 canonical services and excludes generated variants", () => {
  assert.equal(SERVICE_CATALOGUE.length, 385);
  assert.equal(SERVICE_CATALOGUE.filter((s) => s.type === "Base – parcours client").length, 271);
  assert.equal(SERVICE_CATALOGUE.filter((s) => s.type === "Base – documentation").length, 35);
  assert.equal(SERVICE_CATALOGUE.filter((s) => s.type === "Proposé – diversification").length, 79);
  assert.equal(SERVICE_CATALOGUE.some((s) => s.type === "Variante"), false);
});

test("preserves source IDs, application and microservice mapping", () => {
  assert.equal(getServiceById("SVC-0029").name, "Création wallet");
  assert.equal(getServiceById("SVC-0029").microservice, "wallet-service");
  assert.equal(getServicesByApplication("KimiaPay").length, 42);
  assert.ok(getServicesByMicroservice("mobilemoney-adapter").some((s) => s.id === "SVC-0043"));
});

test("source status totals are 15 pilot, 291 simulated and 79 later", () => {
  assert.equal(getServicesByStatus("Réel pilote (janv. 2027)").length, 15);
  assert.equal(getServicesByStatus("Simulé (prêt à brancher)").length, 291);
  assert.equal(getServicesByStatus("Plus tard (autorisation/partenaire)").length, 79);
});

test("catalogue validation detects duplicate IDs and incomplete rows", () => {
  assert.deepEqual(validateServiceCatalogue(), { valid: true, errors: [] });
  const broken = validateServiceCatalogue([{ id: "bad", name: "", application: "", microservice: "", priority: "P1", status: "later" }]);
  assert.equal(broken.valid, false);
  assert.ok(broken.errors.includes("invalid_service_id:bad"));
  assert.ok(broken.errors.includes("incomplete_service:bad"));
  assert.ok(broken.errors.includes("priority_status_mismatch:bad"));
  assert.ok(broken.errors.length >= 2);
});
