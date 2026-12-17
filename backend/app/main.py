"""AXIA Core HTTP entrypoint."""
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Query

from . import db
from .config import settings
from .core.authentication import Principal, get_current_principal, require
from .core.authorization import Permission
from .core.kernel import KimiaKernel

kernel = KimiaKernel.build()


@asynccontextmanager
async def lifespan(_: FastAPI):
    await kernel.start()
    yield
    await kernel.stop()


app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)


@app.get("/health/live", tags=["health"])
def liveness():
    return {"status": "alive", "service": "axia-core"}


@app.get("/health/ready", tags=["health"])
def readiness():
    try:
        database_ready = db.check_database()
    except Exception as exc:
        raise HTTPException(status_code=503, detail="database unavailable") from exc
    if not database_ready:
        raise HTTPException(status_code=503, detail="database unavailable")
    return {
        "status": "ready",
        "database": "connected",
        "kernel": "started" if kernel.started else "stopped",
    }


@app.get(settings.api_prefix + "/system", tags=["system"])
def system_status(_: Principal = Depends(require(Permission.SYSTEM_OPERATE))):
    assessment = kernel.sandra.assess(kernel.agents)
    return {
        "kernel": "started" if kernel.started else "stopped",
        "supervisor": assessment.__dict__,
        "agents": [agent.__dict__ for agent in kernel.agents.list()],
        "memory": "volatile-process-local",
    }


@app.get(settings.api_prefix + "/platforms", tags=["platforms"])
def platforms(_: Principal = Depends(require(Permission.PLATFORM_READ))):
    try:
        return {"items": db.list_platforms()}
    except Exception as exc:
        raise HTTPException(status_code=503, detail="platform registry unavailable") from exc


@app.get(settings.api_prefix + "/platforms/{code}", tags=["platforms"])
def platform_detail(
    code: str,
    _: Principal = Depends(require(Permission.PLATFORM_READ)),
):
    normalized = code.upper()
    if len(normalized) != 4 or not normalized.startswith("MP") or not normalized[2:].isdigit():
        raise HTTPException(status_code=404, detail="platform not found")
    try:
        item = db.get_platform(normalized)
    except Exception as exc:
        raise HTTPException(status_code=503, detail="platform registry unavailable") from exc
    if item is None:
        raise HTTPException(status_code=404, detail="platform not found")
    return item


@app.get(settings.api_prefix + "/audit", tags=["audit"])
def audit_events(
    limit: int = Query(default=100, ge=1, le=200),
    principal: Principal = Depends(require(Permission.AUDIT_READ)),
):
    try:
        items = db.list_audit_events(principal.organization_id, limit)
    except Exception as exc:
        raise HTTPException(status_code=503, detail="audit service unavailable") from exc
    return {"items": items, "limit": limit}


@app.get(settings.api_prefix + "/me", tags=["identity"])
def me(principal: Principal = Depends(get_current_principal)):
    return {
        "identity_id": principal.identity_id,
        "subject": principal.subject,
        "organization_id": principal.organization_id,
        "role": principal.role,
    }
