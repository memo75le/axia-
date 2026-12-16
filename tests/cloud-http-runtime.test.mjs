import test from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { once } from "node:events";
import { createAxiaHttpServer } from "../src/cloud/http-server.js";
import { PersistentTaskQueue } from "../src/cloud/persistent-task-queue.js";

test("persistent queue survives recreation and enforces worker ownership", () => {
  const directory = mkdtempSync(join(tmpdir(), "axia-queue-"));
  try {
    const filePath = join(directory, "tasks.json");
    const first = new PersistentTaskQueue({ filePath });
    const task = first.enqueue({ type: "docs.audit", payload: { document: "AXIA" } });
    const claimed = first.claimNext("worker-a");
    assert.equal(claimed.id, task.id);
    assert.throws(() => first.complete(task.id, {}, "worker-b"), /different worker/);
    const second = new PersistentTaskQueue({ filePath });
    assert.equal(second.get(task.id).status, "running");
    assert.equal(second.complete(task.id, { passed: true }, "worker-a").status, "completed");
    assert.equal(new PersistentTaskQueue({ filePath }).get(task.id).result.passed, true);
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
});

test("persistent queue refuses corrupt data and validates filters", () => {
  const directory = mkdtempSync(join(tmpdir(), "axia-queue-"));
  try {
    const filePath = join(directory, "tasks.json");
    const queue = new PersistentTaskQueue({ filePath });
    queue.enqueue({ type: "test" });
    assert.throws(() => queue.list({ status: "unknown" }), /Unknown task status/);
    assert.throws(() => queue.list({ limit: 501 }), /between 1 and 500/);
    writeFileSync(filePath, "{broken");
    assert.throws(() => new PersistentTaskQueue({ filePath }), /not valid JSON/);
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
});

test("HTTP runtime exposes health, enqueue, list and worker lifecycle", async () => {
  const directory = mkdtempSync(join(tmpdir(), "axia-http-"));
  const queue = new PersistentTaskQueue({ filePath: join(directory, "tasks.json") });
  const server = createAxiaHttpServer({ queue });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const address = server.address();
  const base = "http://127.0.0.1:" + address.port;
  try {
    const health = await fetch(base + "/health");
    assert.equal(health.status, 200);
    assert.equal((await health.json()).externalProviders, false);
    const created = await fetch(base + "/v1/tasks", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ type: "agent.plan", payload: { goal: "test" } })
    });
    assert.equal(created.status, 201);
    const task = (await created.json()).task;
    const claim = await fetch(base + "/v1/workers/worker-test/claim", { method: "POST" });
    assert.equal((await claim.json()).task.id, task.id);
    const complete = await fetch(base + "/v1/tasks/" + task.id + "/complete", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ workerId: "worker-test", result: { ok: true } })
    });
    assert.equal((await complete.json()).task.status, "completed");
    const listed = await fetch(base + "/v1/tasks");
    assert.equal((await listed.json()).tasks.length, 1);
  } finally {
    server.close();
    await once(server, "close");
    rmSync(directory, { recursive: true, force: true });
  }
});

test("HTTP runtime refuses non-loopback binding", () => {
  assert.throws(() => createAxiaHttpServer({ host: "0.0.0.0" }), /loopback/);
});

test("HTTP runtime reads task details and supports failure transition", async () => {
  const directory = mkdtempSync(join(tmpdir(), "axia-http-fail-"));
  const queue = new PersistentTaskQueue({ filePath: join(directory, "tasks.json") });
  const server = createAxiaHttpServer({ queue });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const base = "http://127.0.0.1:" + server.address().port;
  try {
    const created = await fetch(base + "/v1/tasks", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ type: "agent.review" })
    });
    const task = (await created.json()).task;
    const detail = await fetch(base + "/v1/tasks/" + task.id);
    assert.equal((await detail.json()).task.id, task.id);
    await fetch(base + "/v1/workers/worker-fail/claim", { method: "POST" });
    const failed = await fetch(base + "/v1/tasks/" + task.id + "/fail", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ workerId: "worker-fail", error: "Test failure" })
    });
    assert.equal((await failed.json()).task.status, "failed");
    assert.equal((await fetch(base + "/v1/tasks/not-a-task")).status, 404);
  } finally {
    server.close();
    await once(server, "close");
    rmSync(directory, { recursive: true, force: true });
  }
});

test("HTTP runtime rejects malformed JSON and invalid list filters", async () => {
  const directory = mkdtempSync(join(tmpdir(), "axia-http-invalid-"));
  const queue = new PersistentTaskQueue({ filePath: join(directory, "tasks.json") });
  const server = createAxiaHttpServer({ queue });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const base = "http://127.0.0.1:" + server.address().port;
  try {
    const malformed = await fetch(base + "/v1/tasks", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: "{invalid"
    });
    assert.equal(malformed.status, 400);
    const invalidFilter = await fetch(base + "/v1/tasks?status=unknown");
    assert.equal(invalidFilter.status, 400);
  } finally {
    server.close();
    await once(server, "close");
    rmSync(directory, { recursive: true, force: true });
  }
});
