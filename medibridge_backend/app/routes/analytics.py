"""
Pandas Healthcare Analytics Router
Calculates aggregated system metrics from DB queries using Pandas.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.schemas.ai import (
    AppointmentAnalyticsOut, DoctorUtilizationAnalyticsOut,
    EmergencyHospitalAnalyticsOut
)
from app.schemas.common import SuccessResponse
from app.services.analytics_service import analytics_service
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/analytics", tags=["Healthcare Analytics (Pandas)"])


@router.get("/appointments", response_model=SuccessResponse[AppointmentAnalyticsOut], summary="Appointment rates & wait times")
def get_appointment_metrics(
    current_user=Depends(require_roles("ADMIN", "HOSPITAL", "DOCTOR")),
    db: Session = Depends(get_db)
):
    """Calculates completion rates, cancellations, no-show rates, and wait times via Pandas."""
    metrics = analytics_service.get_appointment_analytics(db)
    return success_envelope(metrics, message="Appointment analytics computed")


@router.get("/doctors", response_model=SuccessResponse[DoctorUtilizationAnalyticsOut], summary="Doctor specialty & utilization stats")
def get_doctor_metrics(
    current_user=Depends(require_roles("ADMIN", "HOSPITAL")),
    db: Session = Depends(get_db)
):
    """Computes active doctor ratios, fee averages, and specialty density."""
    metrics = analytics_service.get_doctor_utilization(db)
    return success_envelope(metrics, message="Doctor utilization analytics computed")


@router.get("/emergency", response_model=SuccessResponse[EmergencyHospitalAnalyticsOut], summary="Hospital bed & emergency load")
def get_emergency_hospital_metrics(
    current_user=Depends(require_roles("ADMIN", "HOSPITAL", "AMBULANCE")),
    db: Session = Depends(get_db)
):
    """Computes bed occupancy rates and active emergency demand."""
    metrics = analytics_service.get_emergency_hospital_analytics(db)
    return success_envelope(metrics, message="Emergency & bed analytics computed")
