"""
Patients Router
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.user import User
from app.models.patient import Patient
from app.schemas.auth import PatientProfileUpdate, PatientOut
from app.schemas.common import SuccessResponse
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/patients", tags=["Patients"])


@router.get("/me", response_model=SuccessResponse[PatientOut], summary="Get current patient profile")
def get_patient_profile(
    current_user: User = Depends(require_roles("PATIENT", "ADMIN")),
    db: Session = Depends(get_db)
):
    """Returns the patient medical profile for the logged in patient."""
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        patient = Patient(user_id=current_user.id)
        db.add(patient)
        db.commit()
        db.refresh(patient)

    return success_envelope(PatientOut.model_validate(patient), message="Patient profile retrieved")


@router.put("/me", response_model=SuccessResponse[PatientOut], summary="Update patient profile")
def update_patient_profile(
    req: PatientProfileUpdate,
    current_user: User = Depends(require_roles("PATIENT", "ADMIN")),
    db: Session = Depends(get_db)
):
    """Updates emergency contact, blood group, allergies, and chronic conditions."""
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        patient = Patient(user_id=current_user.id)
        db.add(patient)

    for field, val in req.model_dump(exclude_unset=True).items():
        if val is not None:
            setattr(patient, field, val)

    db.commit()
    db.refresh(patient)
    return success_envelope(PatientOut.model_validate(patient), message="Patient profile updated successfully")
