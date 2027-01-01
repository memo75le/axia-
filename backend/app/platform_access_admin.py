"""AXIA global platform-access review; separate from customer organization roles."""
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from . import db
from .core.authentication import Principal, get_current_principal

router = APIRouter(tags=["AXIA platform access governance"])


class AccessDecisionInput(BaseModel):
    decision: Literal["approved", "rejected"]
    note: str = Field(default="", max_length=1000)


def _require_platform_admin(principal: Principal) -> None:
    try:
        allowed = db.is_platform_admin(principal.identity_id)
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Platform administrator registry unavailable") from exc
    if not allowed:
        raise HTTPException(status_code=403, detail="AXIA platform administrator access required")


@router.get("/platform-access/admin/requests")
def list_access_requests(
    status: Literal["pending", "approved", "rejected", "all"] = "pending",
    limit: int = Query(default=100, ge=1, le=200),
    principal: Principal = Depends(get_current_principal),
):
    _require_platform_admin(principal)
    try:
        return {"items": db.list_platform_access_requests(status=status, limit=limit)}
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Platform access request registry unavailable") from exc


@router.post("/platform-access/admin/requests/{request_id}/decision")
def decide_access_request(
    request_id: str,
    payload: AccessDecisionInput,
    principal: Principal = Depends(get_current_principal),
):
    _require_platform_admin(principal)
    try:
        result = db.review_platform_access_request(
            request_id=request_id,
            reviewer_identity_id=principal.identity_id,
            decision=payload.decision,
            note=payload.note.strip(),
        )
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail="AXIA platform administrator access required") from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="Invalid access request identifier") from exc
    except Exception as exc:
        if getattr(exc, "sqlstate", None) == "22P02":
            raise HTTPException(status_code=422, detail="Invalid access request identifier") from exc
        raise HTTPException(status_code=503, detail="Platform access review unavailable") from exc
    if result is None:
        raise HTTPException(status_code=409, detail="Request is missing or no longer pending")
    return result
