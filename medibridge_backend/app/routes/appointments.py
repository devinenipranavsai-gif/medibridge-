"""
Appointments Router with Concurrency Protection and Event History
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.user import User
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.appointment import Appointment, AppointmentStatusEnum, AppointmentEventHistory
from app.schemas.appointment import (
    AppointmentCreateRequest, AppointmentRescheduleRequest, AppointmentCancelRequest,
    AppointmentOut
)
from app.schemas.common import SuccessResponse
from app.services.appointment_service import appointment_service
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/appointments", tags=["Appointments Management"])


@router.post("", response_model=SuccessResponse[AppointmentOut], status_code=status.HTTP_201_CREATED, summary="Book appointment (with Row-Level Lock)")
def book_appointment(
    req: AppointmentCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Books an appointment slot.
    Uses DB row lock to prevent concurrent double-booking of the same doctor time slot.
    """
    # Resolve patient id
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        patient = Patient(user_id=current_user.id)
        db.add(patient)
        db.flush()

    appointment = appointment_service.book_appointment(
        db=db,
        patient_id=patient.id,
        doctor_id=req.doctor_id,
        hospital_id=req.hospital_id,
        scheduled_time=req.scheduled_time,
        duration_minutes=req.duration_minutes,
        reason=req.reason,
        notes=req.notes,
        user_id=current_user.id
    )
    return success_envelope(AppointmentOut.model_validate(appointment), message="Appointment booked successfully")


@router.get("", response_model=SuccessResponse[List[AppointmentOut]], summary="List user appointments")
def list_appointments(
    status_filter: Optional[str] = Query(None, alias="status"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lists appointments relevant to current patient or doctor."""
    query = db.query(Appointment)
    if current_user.role == "PATIENT":
        patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
        if not patient:
            return success_envelope([], message="No appointments found")
        query = query.filter(Appointment.patient_id == patient.id)
    elif current_user.role == "DOCTOR":
        doctor = db.query(Doctor).filter(Doctor.user_id == current_user.id).first()
        if not doctor:
            return success_envelope([], message="No appointments found")
        query = query.filter(Appointment.doctor_id == doctor.id)

    if status_filter:
        query = query.filter(Appointment.status == status_filter)

    appointments = query.order_by(Appointment.scheduled_time.desc()).all()
    return success_envelope(
        [AppointmentOut.model_validate(a) for a in appointments],
        message=f"Retrieved {len(appointments)} appointments"
    )


@router.post("/{appointment_id}/check-in", response_model=SuccessResponse[AppointmentOut], summary="Check-in for appointment")
def check_in_appointment(
    appointment_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Patient check-in at clinical desk; transitions to CHECKED_IN."""
    appointment = appointment_service.process_check_in(db, appointment_id, current_user.id)
    return success_envelope(AppointmentOut.model_validate(appointment), message="Check-in processed")


@router.post("/{appointment_id}/cancel", response_model=SuccessResponse[AppointmentOut], summary="Cancel appointment")
def cancel_appointment(
    appointment_id: str,
    req: AppointmentCancelRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Cancels appointment and records reason in audit trail."""
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")

    prev = appointment.status
    appointment.status = AppointmentStatusEnum.CANCELLED.value
    appointment.cancellation_reason = req.cancellation_reason

    history = AppointmentEventHistory(
        appointment_id=appointment.id,
        previous_status=prev,
        new_status=AppointmentStatusEnum.CANCELLED.value,
        changed_by_user_id=current_user.id,
        note=f"Cancelled: {req.cancellation_reason}"
    )
    db.add(history)
    db.commit()
    db.refresh(appointment)
    return success_envelope(AppointmentOut.model_validate(appointment), message="Appointment cancelled")


@router.post("/{appointment_id}/no-show", response_model=SuccessResponse[AppointmentOut], summary="Mark as No-Show / Missed")
def mark_no_show(
    appointment_id: str,
    reason: str = "Patient missed check-in grace period",
    current_user: User = Depends(require_roles("DOCTOR", "HOSPITAL", "ADMIN")),
    db: Session = Depends(get_db)
):
    """Transitions status to MISSED, releases slot, and logs event."""
    appointment = appointment_service.handle_no_show(db, appointment_id, current_user.id, reason)
    return success_envelope(AppointmentOut.model_validate(appointment), message="Appointment marked as missed; slot released")
