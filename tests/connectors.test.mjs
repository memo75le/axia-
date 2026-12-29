import test from "node:test";
import assert from "node:assert/strict";
import {
  CONNECTOR_REGISTRY,
  assessConnector,
  getConnector,
  getConnectorsByCategory,
} from "../src/connectors/registry.js";

test("connector registry has unique stable identifiers", () => {
  const ids = CONNECTOR_REGISTRY.map((item) => item.id);
  assert.equal(new Set(ids).size, ids.length);
  assert.ok(ids.length >= 15);
});

test("all connectors default to sandbox and cannot enable live mode", () => {
  for (const connector of CONNECTOR_REGISTRY) {
    assert.equal(connector.defaultMode, "sandbox");
    assert.equal(connector.liveEnabled, false);
    assert.equal(connector.initialState, "planned");
  }
});

test("PawaPay is the primary Mobile Money aggregator", () => {
  assert.equal(getConnector("payments.pawapay").priority, "primary");
  assert.equal(getConnectorsByCategory("mobile_money").length, 8);
});

test("missing credentials are reported without exposing secret values", () => {
  const result = assessConnector("payments.pawapay", {});
  assert.equal(result.configured, false);
  assert.deepEqual(result.missingEnv, ["PAWAPAY_API_KEY"]);
  assert.equal("credentials" in result, false);
});

test("configured credentials prove configuration only, never readiness", () => {
  const result = assessConnector("payments.pawapay", { PAWAPAY_API_KEY: "present" });
  assert.equal(result.configured, true);
  assert.equal(result.state, "configured");
  assert.equal(result.ready, false);
  assert.equal(result.mode, "sandbox");
  assert.equal(result.liveEnabled, false);
});

test("an internal connector with no required variables stays not ready", () => {
  const result = assessConnector("identity.kimia_vision", {});
  assert.equal(result.configured, true);
  assert.equal(result.state, "configured");
  assert.equal(result.ready, false);
});

test("unknown connector identifiers fail explicitly", () => {
  assert.throws(() => assessConnector("unknown.connector"), /Unknown AXIA connector/);
});
