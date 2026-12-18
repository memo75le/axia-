import test from "node:test";
import assert from "node:assert/strict";
import { InMemoryTaskQueue } from "../src/cloud/task-queue.js";
import { AgentOrchestrator, UsageBudget } from "../src/agents/orchestrator.js";

test("orchestrator routes a task to the matching specialist and audits lifecycle", async () => {
  const queue = new InMemoryTaskQueue();
  const orchestrator = new AgentOrchestrator({
    queue,
    agents: [{ id: "docs-agent", handles: ["docs.review"], run: async payload => ({ reviewed: payload.file }) }]
  });
  const task = orchestrator.submit({ type: "docs.review", payload: { file: "README.md" } });
  const result = await orchestrator.runNext("worker-1");
  assert.equal(result.id, task.id);
  assert.equal(result.status, "completed");
  assert.deepEqual(result.result, { reviewed: "README.md" });
  assert.deepEqual(orchestrator.auditLog().map(item => item.event), [
    "task.submitted", "agent.started", "task.completed"
  ]);
});

test("orchestrator records failed specialist tasks without hiding the error", async () => {
  const orchestrator = new AgentOrchestrator({
    queue: new InMemoryTaskQueue(),
    agents: [{ id: "qa-agent", handles: ["qa.check"], run: async () => { throw new Error("check failed"); } }]
  });
  orchestrator.submit({ type: "qa.check" });
  const result = await orchestrator.runNext("worker-2");
  assert.equal(result.status, "failed");
  assert.equal(result.error, "check failed");
  assert.equal(orchestrator.auditLog().at(-1).event, "task.failed");
});

test("orchestrator rejects unknown task types and duplicate agents", () => {
  const orchestrator = new AgentOrchestrator({ queue: new InMemoryTaskQueue() });
  orchestrator.register({ id: "build-agent", handles: ["build.run"], run: async () => ({}) });
  assert.throws(() => orchestrator.register({ id: "build-agent", handles: ["build.other"], run: async () => ({}) }), /already registered/);
  assert.throws(() => orchestrator.submit({ type: "unknown.task" }), /No registered agent/);
});

test("usage budget is closed by default and enforces per-task, per-agent and global limits", () => {
  const closed = new UsageBudget();
  assert.equal(closed.authorize({ agentId: "agent-a", taskId: "task-a", estimatedTokens: 10 }).allowed, false);
  const budget = new UsageBudget({ enabled: true, maxTokensPerTask: 10, maxTokensPerAgent: 15, maxTokensTotal: 15, maxCallsPerMinute: 2 });
  assert.equal(budget.authorize({ agentId: "agent-a", taskId: "task-a", estimatedTokens: 8 }).allowed, true);
  budget.record({ agentId: "agent-a", taskId: "task-a", inputTokens: 4, outputTokens: 4, now: 1000 });
  assert.equal(budget.authorize({ agentId: "agent-a", taskId: "task-a", estimatedTokens: 3, now: 1001 }).allowed, false);
  assert.equal(budget.authorize({ agentId: "agent-a", taskId: "task-b", estimatedTokens: 5, now: 1002 }).allowed, true);
  budget.record({ agentId: "agent-a", taskId: "task-b", inputTokens: 3, outputTokens: 2, now: 1002 });
  assert.equal(budget.authorize({ agentId: "agent-b", taskId: "task-c", estimatedTokens: 1, now: 1003 }).allowed, false);
  assert.equal(budget.snapshot().totalTokens, 13);
});
