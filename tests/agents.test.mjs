import test from "node:test";
import assert from "node:assert/strict";
import {
  AGENT_REGISTRY,
  DEVELOPMENT_AGENTS,
  RUNTIME_AGENTS,
  evaluateAgentAction,
  getAgent,
  getAgentsByKind,
} from "../src/agents/registry.js";

test("development Copilot profiles are distinct from runtime agents", () => {
  assert.equal(DEVELOPMENT_AGENTS.length, 5);
  assert.equal(RUNTIME_AGENTS.length, 4);
  assert.equal(getAgentsByKind("github_copilot").length, 5);
  assert.equal(getAgentsByKind("runtime_agent").length, 1);
});

test("agent IDs are unique and stable", () => {
  const ids = AGENT_REGISTRY.map((agent) => agent.id);
  assert.equal(new Set(ids).size, ids.length);
});

test("the documented supervisor and risk roles exist", () => {
  assert.equal(getAgent("sandra").kind, "supervisor");
  assert.equal(getAgent("kimia-guard").kind, "risk_agent");
  assert.equal(getAgent("axia-copilot").kind, "account_copilot");
});

test("sensitive financial actions require human approval and step-up", () => {
  const blocked = evaluateAgentAction({ action:"payment.send" });
  assert.equal(blocked.allowed, false);
  assert.equal(blocked.requiresHumanApproval, true);
  assert.equal(evaluateAgentAction({ action:"payment.send", humanApproval:true }).allowed, false);
  assert.equal(evaluateAgentAction({ action:"payment.send", humanApproval:true, stepUpVerified:true }).allowed, true);
});

test("agents can never read secrets", () => {
  const result = evaluateAgentAction({ action:"secret.read", humanApproval:true, stepUpVerified:true });
  assert.equal(result.allowed, false);
  assert.equal(result.reason, "agents_cannot_read_secrets");
});

test("ordinary navigation and explanation actions are permitted by policy", () => {
  assert.equal(evaluateAgentAction({ action:"account.explain" }).allowed, true);
  assert.equal(evaluateAgentAction({ action:"module.navigate" }).allowed, true);
});
