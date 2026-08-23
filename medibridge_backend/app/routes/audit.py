"""
Audit Log and Compliance Router
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import require_roles
from app.models.audit import AuditLog
from app.schemas.common import BaseSchema, SuccessResponse
from app.utils.helpers import success_envelope
from datetime import datetime

router = APIRouter(prefix="/audit", tags=["Security & Audit Trail"])


class AuditLogOut(BaseSchema):
    id: str
    user_id: Optional[str] = None
    action: str
    resource_type: Optional[str] = None
    resource_id: Optional[str] = None
    ip_address: Optional[str] = None
    details: Optional[str] = None
    timestamp: datetime


@router.get("/logs", response_model=SuccessResponse[List[AuditLogOut]], summary="Query audit logs")
def query_audit_logs(
    action: Optional[str] = Query(None),
    resource_type: Optional[str] = Query(None),
    limit: int = Query(50, le=200),
    current_user=Depends(require_roles("ADMIN")),
    db: Session = Depends(get_db)
):
    """Admin-only endpoint for security and compliance audit inspections."""
    query = db.query(AuditLog)
    if action:
        query = query.filter(AuditLog.action == action)
    if resource_type:
        query = query.filter(AuditLog.resource_type == resource_type)

    logs = query.order_by(AuditLog.timestamp.desc()).limit(limit).all()
    return success_envelope([AuditLogOut.model_validate(l) for l in logs], message=f"Retrieved {len(logs)} audit log entries")
