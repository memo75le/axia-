import test from "node:test";
import assert from "node:assert/strict";
import { loadCloudConfig } from "../src/cloud/runtime-config.js";
import { InMemoryTaskQueue } from "../src/cloud/task-queue.js";

test("cloud config defaults to local and non-billable mode", () => {
  const config = loadCloudConfig({});
  assert.equal(config.mode, "local");
  assert.equal(config.aiProviderEnabled, false);
  assert.equal(config.billingEnabled, false);
  assert.equal(config.deploymentEnabled, false);
  assert.equal(config.port, 8080);
  assert.equal(config.maxConcurrentTasks, 1);
  assert.equal(config.databaseConfigured, false);
  assert.equal(config.queueConfigured, false);
});

test("local mode refuses external providers, billing and deployment", () => {
  assert.throws(() => loadCloudConfig({ AXIA_AI_PROVIDER_ENABLED: "true" }), /Local mode cannot enable/);
  assert.throws(() => loadCloudConfig({ AXIA_BILLING_ENABLED: "true" }), /Local mode cannot enable/);
  assert.throws(() => loadCloudConfig({ AXIA_DEPLOYMENT_ENABLED: "true" }), /Local mode cannot enable/);
});

test("cloud config validates mode, port and concurrency", () => {
  assert.throws(() => loadCloudConfig({ AXIA_CLOUD_MODE: "unknown" }), /AXIA_CLOUD_MODE/);
  assert.throws(() => loadCloudConfig({ AXIA_CLOUD_PORT: "0" }), /positive integer/);
  assert.throws(() => loadCloudConfig({ AXIA_MAX_CONCURRENT_TASKS: "-2" }), /positive integer/);
  const config = loadCloudConfig({
    AXIA_CLOUD_MODE: "development",
    AXIA_CLOUD_PORT: "9000",
    AXIA_MAX_CONCURRENT_TASKS: "4",
    DATABASE_URL: "configured",
    REDIS_URL: "configured"
  });
  assert.equal(config.port, 9000);
  assert.equal(config.maxConcurrentTasks, 4);
  assert.equal(config.databaseConfigured, true);
  assert.equal(config.queueConfigured, true);
  assert.equal("DATABASE_URL" in config, false);
});

test("queue enqueues, claims and completes a task", () => {
  const queue = new InMemoryTaskQueue();
  const queued = queue.enqueue({ type: "documentation.review", payload: { documentId: "doc-1" } });
  assert.equal(queued.status, "queued");
  const running = queue.claimNext("worker-local-1");
  assert.equal(running.id, queued.id);
  assert.equal(running.status, "running");
  const completed = queue.complete(queued.id, { approved: true });
  assert.equal(completed.status, "completed");
  assert.deepEqual(completed.result, { approved: true });
  assert.equal(queue.claimNext("worker-local-2"), null);
});

test("queue validates worker and task transitions", () => {
  const queue = new InMemoryTaskQueue();
  assert.throws(() => queue.enqueue({ type: " " }), /Task type/);
  assert.throws(() => queue.claimNext(" "), /worker ID/);
  const task = queue.enqueue({ type: "test" });
  assert.throws(() => queue.complete(task.id), /Only running tasks/);
  queue.claimNext("worker-1");
  assert.throws(() => queue.fail(task.id, " "), /error description/);
  assert.equal(queue.fail(task.id, "Validation failed").status, "failed");
  assert.throws(() => queue.complete(task.id), /Only running tasks/);
});
