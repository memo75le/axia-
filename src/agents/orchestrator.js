const DEFAULT_POLICY = Object.freeze({
  enabled: false,
  maxTokensPerTask: 4000,
  maxTokensPerAgent: 12000,
  maxTokensTotal: 30000,
  maxCallsPerMinute: 10
});

export class UsageBudget {
  #policy;
  #totalTokens = 0;
  #agentTokens = new Map();
  #taskTokens = new Map();
  #calls = [];

  constructor(policy = {}) {
    this.#policy = { ...DEFAULT_POLICY, ...policy };
    for (const key of ["maxTokensPerTask", "maxTokensPerAgent", "maxTokensTotal", "maxCallsPerMinute"]) {
      if (!Number.isSafeInteger(this.#policy[key]) || this.#policy[key] < 1) {
        throw new Error(key + " must be a positive integer.");
      }
    }
  }

  authorize({ agentId, taskId, estimatedTokens, now = Date.now() }) {
    if (this.#policy.enabled !== true) return { allowed: false, reason: "AI providers are disabled by default." };
    if (!agentId || !taskId || !Number.isSafeInteger(estimatedTokens) || estimatedTokens < 1) {
      throw new Error("agentId, taskId and a positive estimatedTokens value are required.");
    }
    const recentCalls = this.#calls.filter(timestamp => now - timestamp < 60_000);
    if (recentCalls.length >= this.#policy.maxCallsPerMinute) {
      return { allowed: false, reason: "Rate limit reached." };
    }
    if ((this.#taskTokens.get(taskId) ?? 0) + estimatedTokens > this.#policy.maxTokensPerTask) {
      return { allowed: false, reason: "Per-task token budget exceeded." };
    }
    if ((this.#agentTokens.get(agentId) ?? 0) + estimatedTokens > this.#policy.maxTokensPerAgent) {
      return { allowed: false, reason: "Per-agent token budget exceeded." };
    }
    if (this.#totalTokens + estimatedTokens > this.#policy.maxTokensTotal) {
      return { allowed: false, reason: "Global token budget exceeded." };
    }
    return { allowed: true };
  }

  record({ agentId, taskId, inputTokens, outputTokens, now = Date.now() }) {
    for (const [key, value] of Object.entries({ inputTokens, outputTokens })) {
      if (!Number.isSafeInteger(value) || value < 0) throw new Error(key + " must be a non-negative integer.");
    }
    const total = inputTokens + outputTokens;
    const decision = this.authorize({ agentId, taskId, estimatedTokens: total, now });
    if (!decision.allowed) throw new Error(decision.reason);
    this.#totalTokens += total;
    this.#agentTokens.set(agentId, (this.#agentTokens.get(agentId) ?? 0) + total);
    this.#taskTokens.set(taskId, (this.#taskTokens.get(taskId) ?? 0) + total);
    this.#calls.push(now);
    return this.snapshot();
  }

  snapshot() {
    return {
      totalTokens: this.#totalTokens,
      agentTokens: Object.fromEntries(this.#agentTokens),
      taskTokens: Object.fromEntries(this.#taskTokens),
      providerEnabled: this.#policy.enabled === true
    };
  }
}

export class AgentOrchestrator {
  #queue;
  #agents = new Map();
  #audit = [];

  constructor({ queue, agents = [] } = {}) {
    if (!queue || typeof queue.enqueue !== "function" || typeof queue.claimNext !== "function") {
      throw new Error("A compatible task queue is required.");
    }
    this.#queue = queue;
    for (const agent of agents) this.register(agent);
  }

  register({ id, handles, run }) {
    if (typeof id !== "string" || !/^[a-z][a-z0-9-]{1,48}$/.test(id)) throw new Error("Invalid agent ID.");
    if (!Array.isArray(handles) || handles.length === 0 || handles.some(item => typeof item !== "string" || !item.trim())) {
      throw new Error("Agent handles must be a non-empty list of task types.");
    }
    if (typeof run !== "function") throw new Error("Agent run handler must be a function.");
    if (this.#agents.has(id)) throw new Error("Agent already registered: " + id);
    this.#agents.set(id, { id, handles: new Set(handles), run });
  }

  submit({ type, payload = {}, requestedBy = "orchestrator" }) {
    const agent = [...this.#agents.values()].find(item => item.handles.has(type));
    if (!agent) throw new Error("No registered agent handles task type: " + type);
    const task = this.#queue.enqueue({ type, payload, requestedBy });
    this.#audit.push({ event: "task.submitted", taskId: task.id, agentId: agent.id, at: new Date().toISOString() });
    return task;
  }

  async runNext(workerId) {
    const task = this.#queue.claimNext(workerId);
    if (!task) return null;
    const agent = [...this.#agents.values()].find(item => item.handles.has(task.type));
    if (!agent) {
      const failed = this.#queue.fail(task.id, "No agent registered for task type.", workerId);
      this.#audit.push({ event: "task.failed", taskId: task.id, reason: "agent_missing", at: new Date().toISOString() });
      return failed;
    }
    this.#audit.push({ event: "agent.started", taskId: task.id, agentId: agent.id, at: new Date().toISOString() });
    try {
      const result = await agent.run(structuredClone(task.payload), { taskId: task.id, workerId, agentId: agent.id });
      const completed = this.#queue.complete(task.id, result ?? null, workerId);
      this.#audit.push({ event: "task.completed", taskId: task.id, agentId: agent.id, at: new Date().toISOString() });
      return completed;
    } catch (error) {
      const message = error instanceof Error ? error.message : "Agent execution failed.";
      const failed = this.#queue.fail(task.id, message, workerId);
      this.#audit.push({ event: "task.failed", taskId: task.id, agentId: agent.id, at: new Date().toISOString() });
      return failed;
    }
  }

  auditLog() {
    return this.#audit.map(entry => ({ ...entry }));
  }

  listAgents() {
    return [...this.#agents.values()].map(({ id, handles }) => ({ id, handles: [...handles] }));
  }
}
