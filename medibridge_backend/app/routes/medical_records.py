"""
Medical Records and Privacy Access Control Router
Enforces strict consent/relationship-gated access rules.
"""
from typing import List, Optional
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.user import User
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.appointment import Appointment
from app.models.consent import Consent, ConsentStatusEnum
from app.models.medical_record import MedicalRecord
from app.models.audit import AuditLog, AuditActionEnum
from app.schemas.medical_record import MedicalRecordCreateRequest, MedicalRecordOut
from app.schemas.common import SuccessResponse
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/medical-records", tags=["Medical Records & EHR"])


def verify_doctor_record_access(db: Session, doctor_user: User, patient_id: str) -> bool:
    """
    Evaluates whether doctor has permission to access patient records:
    1. Active appointment / established doctor-patient relationship
    OR
    2. Active valid consent granted by the patient
    """
    doctor = db.query(Doctor).filter(Doctor.user_id == doctor_user.id).first()
    if doctor:
        # Check active appointments
        has_appointment = db.query(Appointment).filter(
            Appointment.doctor_id == doctor.id,
            Appointment.patient_id == patient_id
        ).first()
        if has_appointment:
            return True

    # Check active patient consent
    now = datetime.now(timezone.utc)
    active_consent = db.query(Consent).filter(
        Consent.patient_id == patient_id,
        Consent.provider_user_id == doctor_user.id,
        Consent.status == ConsentStatusEnum.ACTIVE.value,
        or_(Consent.expires_at == None, Consent.expires_at > now)
    ).first()

    return bool(active_consent)


@router.get("", response_model=SuccessResponse[List[MedicalRecordOut]], summary="Access medical records (Consent-Gated)")
def get_medical_records(
    patient_id: Optional[str] = Query(None, description="Patient ID (required if Doctor is querying)"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Fetches medical records.
    - If Patient: returns own records.
    - If Doctor: requires established relationship or active Consent.
    - If Unauthorized: returns 403 Forbidden and logs audit.
    """
    if current_user.role == "PATIENT":
        patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
        if not patient:
            return success_envelope([], message="No records found")
        records = db.query(MedicalRecord).filter(MedicalRecord.patient_id == patient.id).order_by(MedicalRecord.created_at.desc()).all()
        return success_envelope([MedicalRecordOut.model_validate(r) for r in records], message="Retrieved patient records")

    if current_user.role in ["DOCTOR", "THERAPIST"]:
        if not patient_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="patient_id query parameter is required for provider lookup")

        has_access = verify_doctor_record_access(db, current_user, patient_id)
        if not has_access:
            # Record unauthorized attempt in audit log
            audit = AuditLog(
                user_id=current_user.id,
                action=AuditActionEnum.RECORD_VIEW.value,
                resource_type="MEDICAL_RECORD",
                resource_id=f"patient:{patient_id}",
                details="UNAUTHORIZED ACCESS ATTEMPT: Denied due to missing patient consent or active relationship"
            )
            db.add(audit)
            db.commit()
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: No active patient-provider relationship or valid consent found for this patient"
            )

        # Log authorized view
        audit = AuditLog(
            user_id=current_user.id,
            action=AuditActionEnum.RECORD_VIEW.value,
            resource_type="MEDICAL_RECORD",
            resource_id=f"patient:{patient_id}",
            details="Authorized access granted via relationship/consent"
        )
        db.add(audit)
        db.commit()

        records = db.query(MedicalRecord).filter(MedicalRecord.patient_id == patient_id).order_by(MedicalRecord.created_at.desc()).all()
        return success_envelope([MedicalRecordOut.model_validate(r) for r in records], message="Records retrieved under authorized consent")

    if current_user.role == "ADMIN":
        records = db.query(MedicalRecord).order_by(MedicalRecord.created_at.desc()).limit(100).all()
        return success_envelope([MedicalRecordOut.model_validate(r) for r in records], message="Admin records list")

    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")


@router.post("", response_model=SuccessResponse[MedicalRecordOut], status_code=status.HTTP_201_CREATED, summary="Create medical record")
def create_medical_record(
    req: MedicalRecordCreateRequest,
    current_user: User = Depends(require_roles("DOCTOR", "ADMIN")),
    db: Session = Depends(get_db)
):
    doctor = db.query(Doctor).filter(Doctor.user_id == current_user.id).first()
    
    record = MedicalRecord(
        patient_id=req.patient_id,
        created_by_doctor_id=doctor.id if doctor else None,
        record_type=req.record_type.value,
        title=req.title,
        description=req.description,
        diagnosis_codes=req.diagnosis_codes,
        prescription_data=req.prescription_data,
        file_url=req.file_url
    )
    db.add(record)
    db.flush()

    audit = AuditLog(
        user_id=current_user.id,
        action=AuditActionEnum.RECORD_UPDATE.value,
        resource_type="MEDICAL_RECORD",
        resource_id=record.id,
        details=f"Created {req.record_type.value} for Patient {req.patient_id}"
    )
    db.add(audit)
    db.commit()
    db.refresh(record)

    return success_envelope(MedicalRecordOut.model_validate(record), message="Medical record created")
