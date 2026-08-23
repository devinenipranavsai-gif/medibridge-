"""
Laboratories, Pharmacies, and Therapies Routers
"""
from typing import List, Optional
from datetime import datetime, timezone
import json
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.user import User
from app.models.patient import Patient
from app.models.laboratory import Laboratory, LabBooking
from app.models.pharmacy import Pharmacy, PharmacyOrder
from app.models.therapy import Therapist, TherapySession
from app.schemas.laboratory import (
    LabOut, LabBookingCreateRequest, LabBookingOut,
    PharmacyOut, PharmacyOrderCreateRequest, PharmacyOrderOut,
    TherapistOut, TherapySessionCreateRequest, TherapySessionOut
)
from app.schemas.common import SuccessResponse
from app.utils.helpers import success_envelope

labs_router = APIRouter(prefix="/labs", tags=["Laboratories & Diagnostics"])
pharmacy_router = APIRouter(prefix="/pharmacies", tags=["Pharmacies & Medication Orders"])
therapy_router = APIRouter(prefix="/therapies", tags=["Therapies & Rehabilitation"])


# Labs
@labs_router.get("", response_model=SuccessResponse[List[LabOut]], summary="Search laboratories")
def list_labs(city: Optional[str] = Query(None), db: Session = Depends(get_db)):
    query = db.query(Laboratory)
    if city:
        query = query.filter(Laboratory.city.ilike(f"%{city}%"))
    labs = query.all()
    return success_envelope([LabOut.model_validate(l) for l in labs], message="Labs retrieved")


@labs_router.post("/book", response_model=SuccessResponse[LabBookingOut], status_code=status.HTTP_201_CREATED, summary="Book lab diagnostic test")
def book_lab_test(
    req: LabBookingCreateRequest,
    current_user: User = Depends(require_roles("PATIENT")),
    db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        patient = Patient(user_id=current_user.id)
        db.add(patient)
        db.flush()

    booking = LabBooking(
        patient_id=patient.id,
        lab_id=req.lab_id,
        test_name=req.test_name,
        sample_collection_type=req.sample_collection_type,
        price=45.0,
        price_type="VERIFIED",
        status="BOOKED",
        scheduled_date=req.scheduled_date
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return success_envelope(LabBookingOut.model_validate(booking), message="Lab test booked")


# Pharmacy
@pharmacy_router.get("", response_model=SuccessResponse[List[PharmacyOut]], summary="Search pharmacies")
def list_pharmacies(city: Optional[str] = Query(None), db: Session = Depends(get_db)):
    query = db.query(Pharmacy)
    if city:
        query = query.filter(Pharmacy.city.ilike(f"%{city}%"))
    pharmacies = query.all()
    return success_envelope([PharmacyOut.model_validate(p) for p in pharmacies], message="Pharmacies retrieved")


@pharmacy_router.post("/orders", response_model=SuccessResponse[PharmacyOrderOut], status_code=status.HTTP_201_CREATED, summary="Place pharmacy order with prescription")
def place_order(
    req: PharmacyOrderCreateRequest,
    current_user: User = Depends(require_roles("PATIENT")),
    db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        patient = Patient(user_id=current_user.id)
        db.add(patient)
        db.flush()

    order = PharmacyOrder(
        patient_id=patient.id,
        pharmacy_id=req.pharmacy_id,
        medical_record_id=req.medical_record_id,
        items_json=req.items_json,
        total_amount=32.50,
        status="PENDING_VERIFICATION",
        verified_by_pharmacist=False,
        delivery_address=req.delivery_address
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return success_envelope(PharmacyOrderOut.model_validate(order), message="Pharmacy order submitted for prescription verification")


# Therapy
@therapy_router.get("", response_model=SuccessResponse[List[TherapistOut]], summary="Search therapists")
def list_therapists(
    specialty_type: Optional[str] = Query(None, description="e.g. PHYSIOTHERAPY, MENTAL_HEALTH"),
    city: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Therapist)
    if specialty_type:
        query = query.filter(Therapist.specialty_type == specialty_type)
    if city:
        query = query.filter(Therapist.city.ilike(f"%{city}%"))
    therapists = query.all()
    return success_envelope([TherapistOut.model_validate(t) for t in therapists], message="Therapists retrieved")


@therapy_router.post("/sessions", response_model=SuccessResponse[TherapySessionOut], status_code=status.HTTP_201_CREATED, summary="Book therapy session")
def book_therapy_session(
    req: TherapySessionCreateRequest,
    current_user: User = Depends(require_roles("PATIENT")),
    db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        patient = Patient(user_id=current_user.id)
        db.add(patient)
        db.flush()

    session = TherapySession(
        patient_id=patient.id,
        therapist_id=req.therapist_id,
        session_type=req.session_type,
        scheduled_time=req.scheduled_time,
        duration_minutes=req.duration_minutes,
        status="SCHEDULED"
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return success_envelope(TherapySessionOut.model_validate(session), message="Therapy session scheduled")
