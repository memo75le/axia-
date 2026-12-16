import { randomUUID } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";

const TERMINAL_STATES = new Set(["completed", "failed"]);
const VALID_STATES = new Set(["queued", "running", "completed", "failed"]);

/**
 * Dependency-free durable queue for local development and deterministic tests.
 * Writes are atomic within the same filesystem. This is not a distributed queue.
 */
export class PersistentTaskQueue {
  #filePath;
  #tasks = new Map();
  #sequence = 0;

  constructor({ filePath = ".axia/tasks.json" } = {}) {
    if (typeof filePath !== "string" || !filePath.trim()) {
      throw new Error("A queue file path is required.");
    }
    this.#filePath = resolve(filePath);
    this.#load();
  }

  enqueue({ type, payload = {}, requestedBy = "system" }) {
    if (typeof type !== "string" || !type.trim()) throw new Error("Task type is required.");
    if (typeof requestedBy !== "string" || !requestedBy.trim()) {
      throw new Error("requestedBy must be a non-empty string.");
    }
    const task = {
      id: "axia-task-" + randomUUID(),
      sequence: ++this.#sequence,
      type: type.trim(),
      payload: cloneJson(payload),
      requestedBy: requestedBy.trim(),
      status: "queued",
      createdAt: new Date().toISOString(),
      startedAt: null,
      finishedAt: null,
      workerId: null,
      result: null,
      error: null
    };
    this.#tasks.set(task.id, task);
    this.#persist();
    return this.get(task.id);
  }

  claimNext(workerId) {
    if (typeof workerId !== "string" || !workerId.trim()) {
      throw new Error("A worker ID is required.");
    }
    const next = [...this.#tasks.values()]
      .filter(task => task.status === "queued")
      .sort((a, b) => a.sequence - b.sequence)[0];
    if (!next) return null;
    next.status = "running";
    next.workerId = workerId.trim();
    next.startedAt = new Date().toISOString();
    this.#persist();
    return this.get(next.id);
  }

  complete(taskId, result = null, workerId = undefined) {
    const task = this.#requireRunning(taskId, workerId);
    task.status = "completed";
    task.result = cloneJson(result);
    task.finishedAt = new Date().toISOString();
    this.#persist();
    return this.get(taskId);
  }

  fail(taskId, error, workerId = undefined) {
    const task = this.#requireRunning(taskId, workerId);
    if (typeof error !== "string" || !error.trim()) {
      throw new Error("A non-empty error description is required.");
    }
    task.status = "failed";
    task.error = error.trim().slice(0, 2000);
    task.finishedAt = new Date().toISOString();
    this.#persist();
    return this.get(taskId);
  }

  get(taskId) {
    const task = this.#tasks.get(taskId);
    return task ? cloneJson(task) : null;
  }

  list({ status, limit = 100 } = {}) {
    if (!Number.isSafeInteger(limit) || limit < 1 || limit > 500) {
      throw new Error("limit must be an integer between 1 and 500.");
    }
    if (status !== undefined && !VALID_STATES.has(status)) {
      throw new Error("Unknown task status.");
    }
    return [...this.#tasks.values()]
      .filter(task => status === undefined || task.status === status)
      .sort((a, b) => a.sequence - b.sequence)
      .slice(0, limit)
      .map(cloneJson);
  }

  #requireRunning(taskId, workerId) {
    const task = this.#tasks.get(taskId);
    if (!task) throw new Error("Unknown task: " + taskId);
    if (TERMINAL_STATES.has(task.status) || task.status !== "running") {
      throw new Error("Only running tasks can be completed or failed.");
    }
    if (workerId !== undefined && task.workerId !== workerId) {
      throw new Error("Task is assigned to a different worker.");
    }
    return task;
  }

  #load() {
    if (!existsSync(this.#filePath)) return;
    let parsed;
    try {
      parsed = JSON.parse(readFileSync(this.#filePath, "utf8"));
    } catch {
      throw new Error("Queue file is not valid JSON; refusing to overwrite it.");
    }
    if (!parsed || parsed.version !== 1 || !Array.isArray(parsed.tasks)) {
      throw new Error("Unsupported or invalid queue file format.");
    }
    for (const task of parsed.tasks) {
      if (!task || typeof task.id !== "string" || !VALID_STATES.has(task.status)) {
        throw new Error("Queue file contains an invalid task record.");
      }
      this.#tasks.set(task.id, task);
      this.#sequence = Math.max(this.#sequence, Number(task.sequence) || 0);
    }
  }

  #persist() {
    mkdirSync(dirname(this.#filePath), { recursive: true });
    const temporaryPath = this.#filePath + "." + process.pid + ".tmp";
    const document = JSON.stringify({
      version: 1,
      updatedAt: new Date().toISOString(),
      tasks: [...this.#tasks.values()]
    }, null, 2);
    writeFileSync(temporaryPath, document, { encoding: "utf8", mode: 0o600 });
    renameSync(temporaryPath, this.#filePath);
  }
}

function cloneJson(value) {
  if (value === undefined) return null;
  const serialized = JSON.stringify(value);
  if (serialized === undefined) throw new Error("Task data must be JSON serializable.");
  return JSON.parse(serialized);
}
