"""Optional FastAPI surface for manifest validation and status inspection."""
from __future__ import annotations

import json
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from orchestration.runtime.engine import DAGValidationError, TaskSpec, SegmentedOrchestrator, AgentSpec

app = FastAPI(title="AXIA Streaming Orchestrator", version="0.2.0")
engine = SegmentedOrchestrator(
    agents=[AgentSpec(agent_id="AG-ROUTER-DEMO", scope=["*"], allowed_tools=[])],
    max_concurrency=1,
)


class ManifestTask(BaseModel):
    task_id: str
    chunk_id: str
    dependencies: list[str] = Field(default_factory=list)
    parent_task: str | None = None
    priority: int = 50
    source_scope: dict
    tools: list[str] = Field(default_factory=list)
    token_budget: int = 4096
    time_budget: float = 60
    max_retries: int = 0
    idempotency_key: str | None = None
    rollback_ref: str | None = None


class Manifest(BaseModel):
    run_id: str
    trace_id: str
    max_concurrency: int = Field(ge=1, le=256)
    tasks: list[ManifestTask]


@app.get("/health")
async def health():
    return {"status":"ok","mode":"reference_only","llm_connected":False,"persistent_store_connected":False}


@app.get("/agents")
async def agents():
    return [{
        "agent_id":a.agent_id,"status":a.status,"scope":a.scope,
        "allowed_tools":a.allowed_tools,"lease_owner":a.lease_owner,
        "lease_until":a.lease_until,"heartbeat_at":a.heartbeat_at
    } for a in engine.agents.values()]


@app.post("/tasks/validate")
async def validate_manifest(manifest: Manifest):
    tasks = [TaskSpec.from_dict(task.model_dump()) for task in manifest.tasks]
    try:
        engine.validate_dag(tasks)
    except DAGValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return {
        "run_id":manifest.run_id,"trace_id":manifest.trace_id,
        "task_count":len(tasks),"max_concurrency":manifest.max_concurrency,
        "valid":True,"execution_enabled":False
    }


@app.get("/events")
async def events(after: int = 0):
    async def event_stream():
        async for event in engine.journal.stream(after):
            payload = json.dumps(event, ensure_ascii=False, separators=(",", ":"))
            yield f"id: {event['sequence_no']}\nevent: {event['event_type']}\ndata: {payload}\n\n"
    return StreamingResponse(event_stream(), media_type="text/event-stream")


@app.get("/dashboard")
async def dashboard():
    return {
        "service":"AXIA Streaming Orchestrator",
        "mode":"reference_only",
        "agents":await agents(),
        "recent_events":engine.journal.events[-100:],
        "audit_chain_valid":engine.journal.verify()
    }
