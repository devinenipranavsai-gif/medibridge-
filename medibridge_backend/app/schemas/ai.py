"""
AI Guidance and Pandas Analytics Schemas
"""
from typing import Optional, List, Dict, Any
from pydantic import Field
from app.schemas.common import BaseSchema

DISCLAIMER_TEXT = (
    "DISCLAIMER: MediBridge AI triage is an automated clinical guidance tool and DOES NOT provide medical diagnosis, "
    "treatment, or prescriptions. For medical emergencies, call your local emergency services (911/112) or dispatch an ambulance immediately."
)


class AIChatRequest(BaseSchema):
    message: str = Field(..., min_length=2, description="Patient symptom or inquiry")
    patient_age: Optional[int] = None
    patient_gender: Optional[str] = None
    known_conditions: Optional[str] = None


class AIChatResponse(BaseSchema):
    intent: str
    suggested_specialty: str
    guidance: str
    emergency_flag: bool
    recommended_actions: List[str]
    disclaimer: str = DISCLAIMER_TEXT


class AppointmentAnalyticsOut(BaseSchema):
    total_appointments: int
    completed_count: int
    cancelled_count: int
    missed_count: int
    completion_rate_pct: float
    cancellation_rate_pct: float
    no_show_rate_pct: float
    avg_wait_days: float
    status_breakdown: Dict[str, int]


class DoctorUtilizationAnalyticsOut(BaseSchema):
    total_active_doctors: int
    specialty_distribution: Dict[str, int]
    avg_consultation_fee: float
    top_utilized_specialties: List[Dict[str, Any]]


class EmergencyHospitalAnalyticsOut(BaseSchema):
    total_hospitals: int
    total_beds: int
    available_beds: int
    bed_occupancy_rate_pct: float
    active_emergency_requests: int
    avg_ambulance_response_minutes: float
