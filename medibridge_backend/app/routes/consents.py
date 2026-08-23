"""
Consents Management Router
Allows patients to grant, inspect, and revoke doctor access to their EHR.
"""
from typing import List
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.user import User
from app.models.patient import Patient
from app.models.consent import Consent, ConsentStatusEnum
from app.models.audit import AuditLog, AuditActionEnum
from app.schemas.medical_record import ConsentGrantRequest, ConsentRevokeRequest, ConsentOut
from app.schemas.common import SuccessResponse
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/consents", tags=["Consents & Data Governance"])


@router.post("", response_model=SuccessResponse[ConsentOut], status_code=status.HTTP_201_CREATED, summary="Grant doctor consent")
def grant_consent(
    req: ConsentGrantRequest,
    current_user: User = Depends(require_roles("PATIENT")),
    db: Session = Depends(get_db)
):
    """Patient grants consent to a provider for a specific purpose & time window."""
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        patient = Patient(user_id=current_user.id)
        db.add(patient)
        db.flush()

    expires_at = datetime.now(timezone.utc) + timedelta(days=req.expires_in_days) if req.expires_in_days else None

    consent = Consent(
        patient_id=patient.id,
        provider_user_id=req.provider_user_id,
        purpose=req.purpose,
        data_scope=req.data_scope,
        expires_at=expires_at,
        status=ConsentStatusEnum.ACTIVE.value
    )
    db.add(consent)
    db.flush()

    # Audit log
    audit = AuditLog(
        user_id=current_user.id,
        action=AuditActionEnum.CONSENT_GRANTED.value,
        resource_type="CONSENT",
        resource_id=consent.id,
        details=f"Granted {req.data_scope} access to Provider {req.provider_user_id} for '{req.purpose}'"
    )
    db.add(audit)
    db.commit()
    db.refresh(consent)

    return success_envelope(ConsentOut.model_validate(consent), message="Consent granted successfully")


@router.get("", response_model=SuccessResponse[List[ConsentOut]], summary="List patient consents")
def list_consents(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lists all active and revoked consents for the logged in patient."""
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        return success_envelope([], message="No consents found")

    consents = db.query(Consent).filter(Consent.patient_id == patient.id).order_by(Consent.created_at.desc()).all()
    return success_envelope([ConsentOut.model_validate(c) for c in consents], message="Consents retrieved")


@router.post("/{consent_id}/revoke", response_model=SuccessResponse[ConsentOut], summary="Revoke doctor consent")
def revoke_consent(
    consent_id: str,
    req: ConsentRevokeRequest,
    current_user: User = Depends(require_roles("PATIENT", "ADMIN")),
    db: Session = Depends(get_db)
):
    """Revokes active consent immediately and logs to audit trail."""
    consent = db.query(Consent).filter(Consent.id == consent_id).first()
    if not consent:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Consent record not found")

    consent.status = ConsentStatusEnum.REVOKED.value
    consent.revoked_at = datetime.now(timezone.utc)
    consent.revocation_reason = req.revocation_reason or "Patient revoked access"

    audit = AuditLog(
        user_id=current_user.id,
        action=AuditActionEnum.CONSENT_REVOKED.value,
        resource_type="CONSENT",
        resource_id=consent.id,
        details=f"Consent revoked by user: {consent.revocation_reason}"
    )
    db.add(audit)
    db.commit()
    db.refresh(consent)

    return success_envelope(ConsentOut.model_validate(consent), message="Consent revoked successfully")
