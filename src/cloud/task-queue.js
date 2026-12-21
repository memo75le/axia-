const TERMINAL_STATES = new Set(["completed", "failed"]);

export class InMemoryTaskQueue {
  #tasks = new Map();
  #sequence = 0;

  enqueue({ type, payload = {}, requestedBy = "system" }) {
    if (typeof type !== "string" || !type.trim()) throw new Error("Task type is required.");
    const task = {
      id: "axia-task-" + (++this.#sequence),
      type: type.trim(),
      payload: structuredClone(payload),
      requestedBy,
      status: "queued",
      createdAt: new Date().toISOString(),
      startedAt: null,
      finishedAt: null,
      result: null,
      error: null
    };
    this.#tasks.set(task.id, task);
    return this.get(task.id);
  }

  claimNext(workerId) {
    if (typeof workerId !== "string" || !workerId.trim()) throw new Error("A worker ID is required.");
    const next = [...this.#tasks.values()].find(task => task.status === "queued");
    if (!next) return null;
    next.status = "running";
    next.workerId = workerId;
    next.startedAt = new Date().toISOString();
    return this.get(next.id);
  }

  complete(taskId, result = null) {
    const task = this.#requireRunning(taskId);
    task.status = "completed";
    task.result = structuredClone(result);
    task.finishedAt = new Date().toISOString();
    return this.get(taskId);
  }

  fail(taskId, error) {
    const task = this.#requireRunning(taskId);
    if (typeof error !== "string" || !error.trim()) throw new Error("A non-empty error description is required.");
    task.status = "failed";
    task.error = error.trim();
    task.finishedAt = new Date().toISOString();
    return this.get(taskId);
  }

  get(taskId) {
    const task = this.#tasks.get(taskId);
    return task ? structuredClone(task) : null;
  }

  list() {
    return [...this.#tasks.values()].map(task => structuredClone(task));
  }

  #requireRunning(taskId) {
    const task = this.#tasks.get(taskId);
    if (!task) throw new Error("Unknown task: " + taskId);
    if (TERMINAL_STATES.has(task.status) || task.status !== "running") {
      throw new Error("Only running tasks can be completed or failed.");
    }
    return task;
  }
}
