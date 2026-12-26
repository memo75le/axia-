"""Small, testable in-memory reference engine for AXIA segmented DAG execution.

Production persistence and worker transport are intentionally separate adapters.
No model provider or privileged tool is invoked by this module.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable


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
    status: str = "sleep"
    lease_until: float | None = None
    heartbeat_at: float | None = None
    idle_timeout: float = 60.0


class HashChainJournal:
    """Process-local hash chain for tests/dev; production uses PostgreSQL + WORM."""
    def __init__(self) -> None:
        self.events: list[dict[str, Any]] = []
        self.last_hash = "0" * 64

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
        return record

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
            if task.token_budget < 1 or task.time_budget <= 0 or task.max_retries < 0:
                raise DAGValidationError(f"{task.task_id}: invalid budget or retry limit")
            scope = task.source_scope
            if not isinstance(scope, dict) or not scope:
                raise DAGValidationError(f"{task.task_id}: source_scope must be explicit and non-empty")
            if "max_records" not in scope or int(scope["max_records"]) < 1:
                raise DAGValidationError(f"{task.task_id}: source_scope.max_records must be bounded")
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
        for agent in self.agents.values():
            if agent.status not in {"sleep", "idle"}:
                continue
            if not requested_tools.issubset(set(agent.allowed_tools)):
                continue
            if agent.scope and not any(
                scope == "*" or scope in task.source_scope.get("source_ids", [])
                for scope in agent.scope
            ):
                continue
            return agent
        raise NoEligibleAgent(f"No idle agent can handle task {task.task_id}")

    def _event(self, trace_id: str, run_id: str, task: TaskSpec,
               agent: AgentSpec | None, event_type: str, **extra: Any) -> None:
        self.journal.append({
            "trace_id": trace_id, "run_id": run_id, "task_id": task.task_id,
            "chunk_id": task.chunk_id, "agent_id": agent.agent_id if agent else None,
            "event_type": event_type,
            "source_refs": task.source_scope.get("source_ids", []),
            "tools_called": task.tools, **extra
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

    async def _execute_one(self, agent: AgentSpec, task: TaskSpec,
                           executor: Executor, trace_id: str, run_id: str) -> tuple[bool, dict[str, Any] | None]:
        stop = asyncio.Event()
        heartbeat_task = asyncio.create_task(
            self._heartbeat(agent, stop, trace_id, run_id, task)
        )
        agent.status = "wake"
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
                    self.results[task.task_id] = result
                    self.statuses[task.task_id] = "completed"
                    output = json.dumps(result, sort_keys=True, ensure_ascii=False, default=str)
                    self._event(trace_id, run_id, task, agent, "checkpoint",
                                attempt=attempt, output_hash=hashlib.sha256(output.encode()).hexdigest())
                    self._event(trace_id, run_id, task, agent, "segment_completed", attempt=attempt)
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
            agent.status = "sleep"
            agent.heartbeat_at = time.time()
            self._event(trace_id, run_id, task, agent, "agent_sleep")

    async def run(self, tasks: list[TaskSpec], executor: Executor,
                  trace_id: str | None = None, run_id: str | None = None) -> dict[str, Any]:
        self.validate_dag(tasks)
        trace_id = trace_id or str(uuid.uuid4())
        run_id = run_id or str(uuid.uuid4())
        pending = {task.task_id: task for task in tasks}
        completed: set[str] = set()
        running: dict[asyncio.Task, str] = {}
        limit = min(self.max_concurrency, max(1, len(self.agents)))
        self.journal.append({"trace_id":trace_id,"run_id":run_id,"event_type":"run_started"})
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
                    worker = asyncio.create_task(
                        self._execute_one(agent, task, executor, trace_id, run_id)
                    )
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
            self.journal.append({"trace_id":trace_id,"run_id":run_id,"event_type":"run_completed"})
        except Exception as exc:
            for worker in running:
                worker.cancel()
            if running:
                await asyncio.gather(*running, return_exceptions=True)
            self.journal.append({
                "trace_id":trace_id,"run_id":run_id,"event_type":"run_failed",
                "error_type":type(exc).__name__
            })
            raise
        return {
            "run_id":run_id,"trace_id":trace_id,"status":"completed",
            "completed_tasks":sorted(completed),"results":self.results,
            "journal_hash":self.journal.last_hash,"journal_valid":self.journal.verify()
        }
