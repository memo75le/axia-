import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const registry = JSON.parse(
  await readFile(new URL("../agents/registry/agent-controls.json", import.meta.url), "utf8"),
);

test("le registre décrit exactement les 54 agents historiques sans doublon", () => {
  assert.equal(registry.agent_count, 54);
  assert.equal(registry.agents.length, 54);
  assert.deepEqual(
    registry.agents.map((agent) => agent.id),
    Array.from({ length: 54 }, (_, index) => `AG-${String(index + 1).padStart(3, "0")}`),
  );
  assert.equal(new Set(registry.agents.map((agent) => agent.id)).size, 54);
  assert.equal(registry.agents.filter((agent) => agent.mode === "action").length, 18);
  assert.equal(registry.agents.filter((agent) => agent.mode === "consultation").length, 36);
});

test("chaque fiche hérite des champs de contrôle obligatoires", () => {
  const defaults = registry.defaults;
  for (const field of [
    "data_access",
    "tools",
    "permissions",
    "limits",
    "human_escalation",
    "logging",
    "evaluation",
    "specification_status",
  ]) {
    assert.ok(Object.hasOwn(defaults, field), `default missing: ${field}`);
  }

  for (const agent of registry.agents) {
    assert.ok(agent.id);
    assert.ok(agent.name);
    assert.ok(agent.purpose);
    assert.ok(["consultation", "action"].includes(agent.mode), agent.id);
    assert.ok(agent.scope_note, agent.id);
    assert.ok(Array.isArray(defaults.data_access));
    assert.ok(Array.isArray(defaults.tools));
    assert.ok(Array.isArray(defaults.permissions));
    assert.ok(defaults.limits.length > 0);
    assert.ok(defaults.human_escalation.length > 0);
    assert.ok(defaults.logging.destination.length > 0);
    assert.ok(defaults.evaluation.criteria.length > 0);
  }
});

test("aucun accès aux données, outil ou permission n'est accordé implicitement", () => {
  assert.deepEqual(registry.defaults.data_access, []);
  assert.deepEqual(registry.defaults.tools, []);
  assert.deepEqual(registry.defaults.permissions, []);
  assert.equal(registry.runtime_status, "NOT_CONNECTED");
  assert.equal(registry.runtime_connected, false);
  assert.equal(registry.defaults.specification_status, "SPECIFIED");
});

test("les agents d'action exigent une escalade humaine et une journalisation", () => {
  const actionAgents = registry.agents.filter((agent) => agent.mode === "action");
  assert.ok(actionAgents.length > 0, "at least one action-role profile must be explicit");
  for (const agent of actionAgents) {
    assert.ok(registry.defaults.human_escalation.length > 0, agent.id);
    assert.equal(registry.defaults.logging.required, true, agent.id);
    assert.equal(registry.defaults.approval_required_for_sensitive_actions, true, agent.id);
  }
});

test("les sources et statuts ne présentent pas les spécifications comme des agents actifs", () => {
  assert.equal(registry.source.agent_catalog, "backend/app/core/agent_catalog.py");
  assert.equal(registry.runtime_connected, false);
  assert.ok(registry.source.sources_of_truth.includes("agents/hierarchy/registry.json"));
  assert.ok(registry.source.sources_of_truth.includes("agents/business/registry.json"));
});

test("le schéma JSON documente le contrat strict du registre", async () => {
  const schema = JSON.parse(
    await readFile(new URL("../agents/registry/agent-controls.schema.json", import.meta.url), "utf8"),
  );
  assert.equal(schema.properties.agent_count.const, 54);
  assert.equal(schema.properties.runtime_connected.const, false);
  assert.equal(schema.properties.defaults.properties.data_access.maxItems, 0);
  assert.equal(schema.properties.defaults.properties.tools.maxItems, 0);
  assert.equal(schema.properties.defaults.properties.permissions.maxItems, 0);
});
