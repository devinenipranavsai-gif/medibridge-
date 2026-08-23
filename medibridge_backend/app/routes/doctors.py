"""
Doctors and Hospitals Directory Routers
"""
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.user import User
from app.models.doctor import Doctor
from app.models.hospital import Hospital
from app.schemas.doctor import DoctorOut, DoctorCreateRequest, HospitalOut, HospitalCreateRequest
from app.schemas.common import SuccessResponse
from app.utils.helpers import success_envelope

doctors_router = APIRouter(prefix="/doctors", tags=["Doctors Directory"])
hospitals_router = APIRouter(prefix="/hospitals", tags=["Hospitals & Emergency Facilities"])


@doctors_router.get("", response_model=SuccessResponse[List[DoctorOut]], summary="Search & list doctors")
def list_doctors(
    specialty: Optional[str] = Query(None, description="Filter by specialty (e.g. CARDIOLOGY)"),
    city: Optional[str] = Query(None, description="Filter by city"),
    hospital_id: Optional[str] = Query(None, description="Filter by hospital ID"),
    is_available: Optional[bool] = Query(None, description="Filter by availability"),
    verified_only: bool = Query(True, description="Only show verified doctors"),
    db: Session = Depends(get_db)
):
    """
    Search doctors directory.
    Verification status strictly reflects actual verification record.
    """
    query = db.query(Doctor)
    if specialty:
        query = query.filter(Doctor.specialty.ilike(f"%{specialty}%"))
    if city:
        query = query.filter(Doctor.city.ilike(f"%{city}%"))
    if hospital_id:
        query = query.filter(Doctor.hospital_id == hospital_id)
    if is_available is not None:
        query = query.filter(Doctor.is_available == is_available)
    if verified_only:
        query = query.filter(Doctor.verification_status == "VERIFIED")

    doctors = query.all()
    return success_envelope(
        [DoctorOut.model_validate(d) for d in doctors],
        message=f"Found {len(doctors)} doctors matching search criteria"
    )


@doctors_router.get("/{doctor_id}", response_model=SuccessResponse[DoctorOut], summary="Get doctor profile by ID")
def get_doctor_by_id(doctor_id: str, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Doctor not found")
    return success_envelope(DoctorOut.model_validate(doctor), message="Doctor profile retrieved")


# Hospitals Router
@hospitals_router.get("", response_model=SuccessResponse[List[HospitalOut]], summary="List hospitals with bed availability")
def list_hospitals(
    city: Optional[str] = Query(None, description="Filter by city"),
    has_icu: Optional[bool] = Query(None, description="Filter hospitals with ICU capacity"),
    db: Session = Depends(get_db)
):
    """
    Returns hospitals directory and live bed count.
    Bed availability source is explicitly tracked ('MANUAL_FEED', 'HL7_INTEGRATION', or 'UNKNOWN').
    """
    query = db.query(Hospital)
    if city:
        query = query.filter(Hospital.city.ilike(f"%{city}%"))
    if has_icu:
        query = query.filter(Hospital.icu_available_beds > 0)

    hospitals = query.all()
    return success_envelope(
        [HospitalOut.model_validate(h) for h in hospitals],
        message=f"Found {len(hospitals)} hospitals"
    )


@hospitals_router.get("/{hospital_id}", response_model=SuccessResponse[HospitalOut], summary="Get hospital by ID")
def get_hospital_by_id(hospital_id: str, db: Session = Depends(get_db)):
    hospital = db.query(Hospital).filter(Hospital.id == hospital_id).first()
    if not hospital:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hospital not found")
    return success_envelope(HospitalOut.model_validate(hospital), message="Hospital details retrieved")
