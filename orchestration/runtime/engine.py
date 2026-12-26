"""In-memory reference engine for segmented AXIA DAG execution.

Production persistence and worker transport are separate adapters. No model provider
or privileged tool is invoked by this module.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, AsyncIterator, Awaitable, Callable


@dataclass
class TaskSpec:
    task_id: str
    chunk_id: str
    dependencies: list[str] = field(default_factory=list)
    parent_task: str | None = None
    priority: int = 50
    source_scope: dict[str, Any] = field(default_factory=dict)
    tools: list[str] = field(default_factory=list)
    token_budget: int = 4096
    time_budget: float = 60.0
    max_retries: int = 0
    idempotency_key: str | None = None
    rollback_ref: str | None = None

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> "TaskSpec":
        return cls(**value)


@dataclass
class AgentSpec:
    agent_id: str
    scope: list[str]
    allowed_tools: list[str]
    model_id: str | None = None
    prompt_version: str = "AXIA_TAXONOMY_SPECIALIST_V1"
    status: str = "sleep"
    lease_owner: str | None = None
    lease_until: float | None = None
    heartbeat_at: float | None = None
    idle_timeout: float = 60.0
    last_idle_at: float | None = None


class HashChainJournal:
    """Process-local hash chain for tests/dev; production uses PostgreSQL + WORM."""
    def __init__(self) -> None:
        self.events: list[dict[str, Any]] = []
        self.last_hash = "0" * 64
        self._changed = asyncio.Event()

    def append(self, event: dict[str, Any]) -> dict[str, Any]:
        body = dict(event)
        body.setdefault("occurred_at", time.time())
        body["sequence_no"] = len(self.events) + 1
        body["previous_hash"] = self.last_hash
        canonical = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        digest = hashlib.sha256((self.last_hash + canonical).encode("utf-8")).hexdigest()
        record = {**body, "event_hash": digest}
        self.events.append(record)
        self.last_hash = digest
        self._changed.set()
        return record

    async def stream(self, after_sequence: int = 0) -> AsyncIterator[dict[str, Any]]:
        """Event-driven stream; waits on an event instead of polling."""
        index = max(0, after_sequence)
        while True:
            while index < len(self.events):
                record = self.events[index]
                index += 1
                yield record
            self._changed.clear()
            if index < len(self.events):
                continue
            await self._changed.wait()

    def verify(self) -> bool:
        previous = "0" * 64
        for index, record in enumerate(self.events, start=1):
            if record.get("sequence_no") != index or record.get("previous_hash") != previous:
                return False
            body = {k: v for k, v in record.items() if k != "event_hash"}
            canonical = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
            expected = hashlib.sha256((previous + canonical).encode("utf-8")).hexdigest()
            if record.get("event_hash") != expected:
                return False
            previous = expected
        return True


Executor = Callable[[AgentSpec, TaskSpec], Awaitable[dict[str, Any]]]
RollbackExecutor = Callable[[TaskSpec, dict[str, Any]], Awaitable[None]]


class DAGValidationError(ValueError):
    pass


class NoEligibleAgent(RuntimeError):
    pass


class SegmentedOrchestrator:
    def __init__(self, agents: list[AgentSpec], max_concurrency: int = 8,
                 heartbeat_interval: float = 5.0, journal: HashChainJournal | None = None):
        if max_concurrency < 1:
            raise ValueError("max_concurrency must be >= 1")
        self.agents = {a.agent_id: a for a in agents}
        self.max_concurrency = max_concurrency
        self.heartbeat_interval = heartbeat_interval
        self.journal = journal or HashChainJournal()
        self.results: dict[str, dict[str, Any]] = {}
        self.statuses: dict[str, str] = {}
        self._idle_sleep_tasks: dict[str, asyncio.Task] = {}
        self._task_context: dict[str, tuple[str, str]] = {}
        self._task_specs: dict[str, TaskSpec] = {}

    @staticmethod
    def validate_dag(tasks: list[TaskSpec]) -> None:
        by_id = {task.task_id: task for task in tasks}
        if len(by_id) != len(tasks):
            raise DAGValidationError("task_id values must be unique")
        for task in tasks:
            missing = set(task.dependencies) - by_id.keys()
            if missing:
                raise DAGValidationError(f"{task.task_id}: unknown dependencies {sorted(missing)}")
            if task.task_id in task.dependencies:
                raise DAGValidationError(f"{task.task_id}: self-dependency")
            if task.token_budget < 1 or task.time_budget <= 0 or not 0 <= task.max_retries <= 10:
                raise DAGValidationError(f"{task.task_id}: invalid budget or retry limit")
            if task.max_retries and not task.idempotency_key:
                raise DAGValidationError(f"{task.task_id}: retries require an idempotency_key")
            scope = task.source_scope
            if not isinstance(scope, dict) or not scope:
                raise DAGValidationError(f"{task.task_id}: source_scope must be explicit and non-empty")
            source_ids = scope.get("source_ids", [])
            record_ids = scope.get("record_ids", [])
            segment_uri = scope.get("segment_uri")
            if not source_ids or (not record_ids and not segment_uri):
                raise DAGValidationError(f"{task.task_id}: source_ids and record_ids or segment_uri are required")
            max_records = int(scope.get("max_records", 0))
            if max_records < 1 or len(record_ids) > max_records:
                raise DAGValidationError(f"{task.task_id}: source_scope.max_records must bound the segment")
            if int(scope.get("buffer_records", 0)) < 0 or int(scope.get("prefetch_records", 0)) < 0:
                raise DAGValidationError(f"{task.task_id}: buffer and prefetch cannot be negative")
            if int(scope.get("buffer_records", 0)) > max_records or int(scope.get("prefetch_records", 0)) > max_records:
                raise DAGValidationError(f"{task.task_id}: buffer and prefetch must be bounded by max_records")
            ttl = int(scope.get("cache_ttl_seconds", 0))
            if ttl < 0 or ttl > 86400:
                raise DAGValidationError(f"{task.task_id}: cache TTL must be between 0 and 86400 seconds")

        indegree = {task_id: 0 for task_id in by_id}
        children: dict[str, list[str]] = {task_id: [] for task_id in by_id}
        for task in tasks:
            indegree[task.task_id] = len(task.dependencies)
            for dependency in task.dependencies:
                children[dependency].append(task.task_id)
        ready = [task_id for task_id, degree in indegree.items() if degree == 0]
        visited = 0
        while ready:
            current = ready.pop()
            visited += 1
            for child in children[current]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    ready.append(child)
        if visited != len(tasks):
            raise DAGValidationError("dependency graph contains a cycle")

    def _select_agent(self, task: TaskSpec) -> AgentSpec:
        requested_tools = set(task.tools)
        now = time.time()
        for agent in self.agents.values():
            if agent.status == "idle" and agent.last_idle_at is not None:
                if now - agent.last_idle_at >= agent.idle_timeout:
                    agent.status = "sleep"
                    self.journal.append({"event_type":"agent_idle_timeout","agent_id":agent.agent_id})
            if agent.status not in {"sleep", "idle"}:
                continue
            if not requested_tools.issubset(set(agent.allowed_tools)):
                continue
            if agent.scope and not any(
                scope == "*" or scope in task.source_scope.get("source_ids", [])
                for scope in agent.scope
            ):
                continue
            timer = self._idle_sleep_tasks.pop(agent.agent_id, None)
            if timer:
                timer.cancel()
            return agent
        raise NoEligibleAgent(f"No idle agent can handle task {task.task_id}")

    def _event(self, trace_id: str, run_id: str, task: TaskSpec,
               agent: AgentSpec | None, event_type: str, **extra: Any) -> None:
        self.journal.append({
            "trace_id": trace_id, "run_id": run_id, "task_id": task.task_id,
            "parent_task": task.parent_task, "chunk_id": task.chunk_id,
            "dependencies": task.dependencies, "priority": task.priority,
            "agent_id": agent.agent_id if agent else None,
            "prompt_version": agent.prompt_version if agent else None,
            "model_version": agent.model_id if agent else None,
            "event_type": event_type, "tools_requested": task.tools,
            "source_scope": task.source_scope, **extra
        })

    async def _heartbeat(self, agent: AgentSpec, stop: asyncio.Event,
                         trace_id: str, run_id: str, task: TaskSpec) -> None:
        while not stop.is_set():
            try:
                await asyncio.wait_for(stop.wait(), timeout=self.heartbeat_interval)
            except asyncio.TimeoutError:
                now = time.time()
                agent.heartbeat_at = now
                agent.lease_until = now + task.time_budget
                self._event(trace_id, run_id, task, agent, "heartbeat")

    def _schedule_idle_sleep(self, agent: AgentSpec) -> None:
        idle_since = agent.last_idle_at
        async def sleep_after_timeout() -> None:
            await asyncio.sleep(agent.idle_timeout)
            if agent.status == "idle" and agent.last_idle_at == idle_since:
                agent.status = "sleep"
                self.journal.append({"event_type":"agent_sleep","agent_id":agent.agent_id})
        old = self._idle_sleep_tasks.pop(agent.agent_id, None)
        if old:
            old.cancel()
        self._idle_sleep_tasks[agent.agent_id] = asyncio.create_task(sleep_after_timeout())

    async def _execute_one(self, agent: AgentSpec, task: TaskSpec,
                           executor: Executor, trace_id: str, run_id: str) -> tuple[bool, dict[str, Any] | None]:
        stop = asyncio.Event()
        heartbeat_task = asyncio.create_task(self._heartbeat(agent, stop, trace_id, run_id, task))
        agent.status = "wake"
        agent.lease_owner = agent.agent_id
        self._event(trace_id, run_id, task, agent, "agent_wake")
        agent.status = "busy"
        agent.heartbeat_at = time.time()
        agent.lease_until = agent.heartbeat_at + task.time_budget
        self.statuses[task.task_id] = "running"
        self._event(trace_id, run_id, task, agent, "segment_started")
        try:
            for attempt in range(task.max_retries + 1):
                try:
                    result = await asyncio.wait_for(executor(agent, task), timeout=task.time_budget)
                    if not isinstance(result, dict):
                        raise TypeError("executor must return a dict")
                    used_tools = result.get("tools_called", [])
                    used_sources = result.get("source_refs", [])
                    if not set(used_tools).issubset(set(task.tools)):
                        raise PermissionError("executor reported a tool outside the task allowlist")
                    allowed_sources = set(task.source_scope.get("source_ids", []))
                    if not set(used_sources).issubset(allowed_sources):
                        raise ValueError("executor reported a source outside source_scope")
                    confidence = result.get("confidence")
                    if confidence is not None and not 0 <= float(confidence) <= 1:
                        raise ValueError("confidence must be between 0 and 1")
                    decision_status = result.get("decision_status")
                    if decision_status in {"valide", "rejete"}:
                        raise PermissionError("only a human validator can validate or reject a proposal")
                    if decision_status not in {None, "propose", "a_valider"}:
                        raise ValueError("unsupported decision_status")
                    self.results[task.task_id] = result
                    self.statuses[task.task_id] = decision_status or "completed"
                    output = json.dumps(result, sort_keys=True, ensure_ascii=False, default=str)
                    input_data = json.dumps(task.source_scope, sort_keys=True, ensure_ascii=False)
                    common = {
                        "attempt":attempt, "source_refs":used_sources,
                        "tools_called":used_tools,
                        "input_hash":hashlib.sha256(input_data.encode()).hexdigest(),
                        "output_hash":hashlib.sha256(output.encode()).hexdigest(),
                        "confidence":confidence, "decision_status":decision_status
                    }
                    self._event(trace_id, run_id, task, agent, "checkpoint", **common)
                    self._event(trace_id, run_id, task, agent, "segment_completed", **common)
                    return True, result
                except Exception as exc:
                    self._event(trace_id, run_id, task, agent, "attempt_failed",
                                attempt=attempt, error_type=type(exc).__name__)
                    if attempt >= task.max_retries or not task.idempotency_key:
                        self.statuses[task.task_id] = "failed"
                        self._event(trace_id, run_id, task, agent, "segment_failed")
                        return False, None
            return False, None
        finally:
            stop.set()
            heartbeat_task.cancel()
            await asyncio.gather(heartbeat_task, return_exceptions=True)
            agent.lease_until = None
            agent.lease_owner = None
            agent.status = "idle"
            agent.heartbeat_at = time.time()
            agent.last_idle_at = agent.heartbeat_at
            self._schedule_idle_sleep(agent)
            self._event(trace_id, run_id, task, agent, "agent_idle")

    def human_decide(self, task_id: str, decision: str, validator: str) -> dict[str, Any]:
        """Record a human decision; LLM outputs cannot invoke this method implicitly."""
        if decision not in {"valide", "rejete"}:
            raise ValueError("human decision must be valide or rejete")
        if not validator or not validator.strip():
            raise ValueError("validator identity is required")
        if self.statuses.get(task_id) not in {"propose", "a_valider"}:
            raise ValueError("task has no pending human proposal")
        trace_id, run_id = self._task_context[task_id]
        task = self._task_specs[task_id]
        self.statuses[task_id] = decision
        self._event(trace_id, run_id, task, None, "human_decision",
                    decision_status=decision, validator=validator.strip(), human_approved=True)
        return {"task_id":task_id,"status":decision,"validator":validator.strip()}

    async def run(self, tasks: list[TaskSpec], executor: Executor,
                  trace_id: str | None = None, run_id: str | None = None,
                  rollback_executor: RollbackExecutor | None = None) -> dict[str, Any]:
        self.validate_dag(tasks)
        trace_id = trace_id or str(uuid.uuid4())
        run_id = run_id or str(uuid.uuid4())
        by_id = {task.task_id: task for task in tasks}
        self._task_specs.update(by_id)
        for task_id in by_id:
            self._task_context[task_id] = (trace_id, run_id)
        pending = dict(by_id)
        completed: set[str] = set()
        completed_order: list[str] = []
        running: dict[asyncio.Task, str] = {}
        limit = min(self.max_concurrency, max(1, len(self.agents)))
        self.journal.append({"trace_id":trace_id,"run_id":run_id,"event_type":"run_started",
                             "max_concurrency":limit})
        try:
            while pending or running:
                ready = sorted(
                    (task for task in pending.values()
                     if set(task.dependencies).issubset(completed)),
                    key=lambda item: (-item.priority, item.task_id)
                )
                while ready and len(running) < limit:
                    task = ready.pop(0)
                    agent = self._select_agent(task)
                    pending.pop(task.task_id)
                    self._event(trace_id, run_id, task, agent, "agent_assigned")
                    worker = asyncio.create_task(self._execute_one(agent, task, executor, trace_id, run_id))
                    running[worker] = task.task_id
                if not running:
                    blocked = sorted(pending)
                    raise DAGValidationError(f"tasks blocked by dependencies or no eligible workers: {blocked}")
                done, _ = await asyncio.wait(running, return_when=asyncio.FIRST_COMPLETED)
                for worker in done:
                    task_id = running.pop(worker)
                    success, _ = worker.result()
                    if not success:
                        raise RuntimeError(f"task failed: {task_id}")
                    completed.add(task_id)
                    completed_order.append(task_id)
            self.journal.append({"trace_id":trace_id,"run_id":run_id,"event_type":"run_completed"})
        except Exception as exc:
            for worker in running:
                worker.cancel()
            if running:
                await asyncio.gather(*running, return_exceptions=True)
            if rollback_executor:
                for task_id in reversed(completed_order):
                    task = by_id[task_id]
                    if not task.rollback_ref:
                        continue
                    try:
                        await asyncio.wait_for(rollback_executor(task, self.results[task_id]),timeout=task.time_budget)
                        self.statuses[task_id] = "rolled_back"
                        self._event(trace_id, run_id, task, None, "rollback_completed",
                                    rollback_ref=task.rollback_ref)
                    except Exception as rollback_error:
                        self._event(trace_id, run_id, task, None, "rollback_failed",
                                    rollback_ref=task.rollback_ref,
                                    error_type=type(rollback_error).__name__)
            else:
                for task_id in reversed(completed_order):
                    task = by_id[task_id]
                    if task.rollback_ref:
                        self._event(trace_id, run_id, task, None, "rollback_unavailable",
                                    rollback_ref=task.rollback_ref)
            self.journal.append({
                "trace_id":trace_id,"run_id":run_id,"event_type":"run_failed",
                "error_type":type(exc).__name__
            })
            raise
        return {
            "run_id":run_id,"trace_id":trace_id,"status":"completed",
            "completed_tasks":sorted(completed),"results":self.results,
            "pending_human_validation":[k for k,v in self.statuses.items() if v in {"propose","a_valider"}],
            "journal_hash":self.journal.last_hash,"journal_valid":self.journal.verify()
        }
