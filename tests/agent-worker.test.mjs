import test from "node:test";
import assert from "node:assert/strict";
import { InMemoryTaskQueue } from "../src/cloud/task-queue.js";
import { AgentOrchestrator } from "../src/agents/orchestrator.js";
import { AgentWorker } from "../src/agents/worker.js";

test("worker processes one queued task and reports completion", async () => {
  const orchestrator = new AgentOrchestrator({
    queue: new InMemoryTaskQueue(),
    agents: [{ id: "local-agent", handles: ["local.echo"], run: async payload => ({ echoed: payload.value }) }]
  });
  orchestrator.submit({ type: "local.echo", payload: { value: "AXIA" } });
  const worker = new AgentWorker({ orchestrator, workerId: "worker-local" });
  const result = await worker.runOnce();
  assert.equal(result.status, "completed");
  assert.deepEqual(result.result, { echoed: "AXIA" });
  assert.equal(await worker.runOnce(), null);
});

test("worker runs continuously until an AbortSignal stops it", async () => {
  const orchestrator = new AgentOrchestrator({
    queue: new InMemoryTaskQueue(),
    agents: [{ id: "local-agent", handles: ["local.echo"], run: async () => ({ ok: true }) }]
  });
  orchestrator.submit({ type: "local.echo" });
  const worker = new AgentWorker({ orchestrator, workerId: "worker-loop", idleMs: 50 });
  const controller = new AbortController();
  const completed = [];
  const running = worker.start({ signal: controller.signal, onTask: task => {
    completed.push(task.id);
    controller.abort();
  }});
  await running;
  assert.equal(completed.length, 1);
  assert.equal(orchestrator.auditLog().at(-1).event, "task.completed");
});

test("worker validates identity, polling and shutdown signal", () => {
  const orchestrator = new AgentOrchestrator({ queue: new InMemoryTaskQueue() });
  assert.throws(() => new AgentWorker({ orchestrator, workerId: "x" }), /workerId/);
  assert.throws(() => new AgentWorker({ orchestrator, workerId: "worker-1", idleMs: 10 }), /idleMs/);
  const worker = new AgentWorker({ orchestrator, workerId: "worker-1" });
  assert.throws(() => worker.start(), /AbortSignal/);
});
