export class AgentWorker {
  #orchestrator;
  #workerId;
  #idleMs;
  #running = false;

  constructor({ orchestrator, workerId, idleMs = 1000 } = {}) {
    if (!orchestrator || typeof orchestrator.runNext !== "function") {
      throw new Error("A compatible agent orchestrator is required.");
    }
    if (typeof workerId !== "string" || !/^[a-zA-Z0-9_-]{2,64}$/.test(workerId)) {
      throw new Error("workerId must contain 2 to 64 safe characters.");
    }
    if (!Number.isSafeInteger(idleMs) || idleMs < 50 || idleMs > 60_000) {
      throw new Error("idleMs must be between 50 and 60000.");
    }
    this.#orchestrator = orchestrator;
    this.#workerId = workerId;
    this.#idleMs = idleMs;
  }

  async runOnce() {
    if (this.#running) throw new Error("This worker is already running.");
    this.#running = true;
    try {
      return await this.#orchestrator.runNext(this.#workerId);
    } finally {
      this.#running = false;
    }
  }

  start({ signal, onTask = () => {}, onError = () => {} } = {}) {
    if (this.#running) throw new Error("This worker is already running.");
    if (!signal || typeof signal.addEventListener !== "function" || typeof signal.aborted !== "boolean") {
      throw new Error("An AbortSignal is required for controlled worker shutdown.");
    }
    this.#running = true;
    return this.#runLoop({ signal, onTask, onError });
  }

  async #runLoop({ signal, onTask, onError }) {
    try {
      while (!signal.aborted) {
        try {
          const task = await this.#orchestrator.runNext(this.#workerId);
          if (task) onTask(task);
          else await delay(this.#idleMs, signal);
        } catch (error) {
          onError(error);
          if (!signal.aborted) await delay(this.#idleMs, signal);
        }
      }
    } finally {
      this.#running = false;
    }
  }
}

function delay(milliseconds, signal) {
  if (signal.aborted) return Promise.resolve();
  return new Promise(resolve => {
    const finish = () => {
      clearTimeout(timer);
      signal.removeEventListener("abort", finish);
      resolve();
    };
    const timer = setTimeout(finish, milliseconds);
    signal.addEventListener("abort", finish, { once: true });
  });
}
