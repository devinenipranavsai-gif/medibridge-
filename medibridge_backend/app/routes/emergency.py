"""
Emergency Dispatch and Ambulance GPS Telemetry Router
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.user import User
from app.models.patient import Patient
from app.models.emergency import EmergencyRequest, Ambulance, EmergencyStateEnum
from app.schemas.emergency import (
    EmergencyCreateRequest, EmergencyStatusUpdateRequest, GPSTelemetryUpdate,
    EmergencyRequestOut, AmbulanceOut
)
from app.schemas.common import SuccessResponse
from app.services.emergency_service import emergency_service
from app.services.gps_service import gps_service
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/emergency", tags=["Emergency & Ambulance Dispatch"])


@router.post("", response_model=SuccessResponse[EmergencyRequestOut], status_code=status.HTTP_201_CREATED, summary="Create emergency request & auto-dispatch")
def create_emergency(
    req: EmergencyCreateRequest,
    current_user: Optional[User] = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Triggers emergency dispatch. Automatically pairs nearest hospital with bed availability
    and nearest available ambulance unit.
    """
    patient_id = req.patient_id
    if not patient_id and current_user and current_user.role == "PATIENT":
        patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
        if patient:
            patient_id = patient.id

    emergency = emergency_service.create_and_dispatch_emergency(
        db=db,
        caller_name=req.caller_name,
        caller_phone=req.caller_phone,
        pickup_lat=req.pickup_lat,
        pickup_lng=req.pickup_lng,
        pickup_address=req.pickup_address,
        chief_complaint=req.chief_complaint,
        severity_level=req.severity_level,
        patient_id=patient_id,
        notes=req.notes,
        user_id=current_user.id if current_user else None
    )
    return success_envelope(EmergencyRequestOut.model_validate(emergency), message="Emergency dispatch initiated")


@router.get("", response_model=SuccessResponse[List[EmergencyRequestOut]], summary="List active emergency dispatches")
def list_emergencies(
    state: Optional[str] = Query(None, description="Filter by state"),
    db: Session = Depends(get_db)
):
    query = db.query(EmergencyRequest)
    if state:
        query = query.filter(EmergencyRequest.state == state)
    emergencies = query.order_by(EmergencyRequest.created_at.desc()).all()
    return success_envelope([EmergencyRequestOut.model_validate(e) for e in emergencies], message="Emergency dispatches retrieved")


@router.get("/{emergency_id}", response_model=SuccessResponse[EmergencyRequestOut], summary="Get emergency details by ID")
def get_emergency_by_id(emergency_id: str, db: Session = Depends(get_db)):
    emergency = db.query(EmergencyRequest).filter(EmergencyRequest.id == emergency_id).first()
    if not emergency:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Emergency not found")
    return success_envelope(EmergencyRequestOut.model_validate(emergency), message="Emergency details retrieved")


@router.patch("/{emergency_id}/state", response_model=SuccessResponse[EmergencyRequestOut], summary="Step emergency state machine")
def update_emergency_state(
    emergency_id: str,
    req: EmergencyStatusUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Transitions emergency state: CREATED -> SEARCHING -> HOSPITAL_SELECTED -> AMBULANCE_ASSIGNED -> EN_ROUTE -> ARRIVED -> PATIENT_PICKED_UP -> AT_HOSPITAL -> COMPLETED"""
    updated = emergency_service.transition_state(db, emergency_id, req.state, req.notes)
    return success_envelope(EmergencyRequestOut.model_validate(updated), message=f"Emergency state transitioned to {req.state.value}")


@router.post("/ambulance/{ambulance_id}/location", response_model=SuccessResponse[AmbulanceOut], summary="Update ambulance GPS telemetry")
def update_ambulance_gps(
    ambulance_id: str,
    req: GPSTelemetryUpdate,
    db: Session = Depends(get_db)
):
    """Receives live GPS ping (lat, lng, speed, heading) from vehicle hardware or simulation."""
    amb = gps_service.record_telemetry(
        db=db,
        ambulance_id=ambulance_id,
        lat=req.lat,
        lng=req.lng,
        speed=req.speed,
        heading=req.heading,
        accuracy=req.accuracy
    )
    if not amb:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ambulance not found")
    return success_envelope(AmbulanceOut.model_validate(amb), message="Ambulance telemetry updated")
