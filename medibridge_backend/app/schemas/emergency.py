"""
Emergency and Ambulance Pydantic Schemas
"""
from datetime import datetime
from typing import Optional, List
from pydantic import Field
from app.schemas.common import BaseSchema
from app.models.emergency import EmergencyStateEnum, AmbulanceStatusEnum


class EmergencyCreateRequest(BaseSchema):
    caller_name: str
    caller_phone: str
    pickup_lat: float
    pickup_lng: float
    pickup_address: str
    chief_complaint: str
    severity_level: str = "HIGH"  # CRITICAL, HIGH, MEDIUM
    patient_id: Optional[str] = None
    notes: Optional[str] = None


class EmergencyStatusUpdateRequest(BaseSchema):
    state: EmergencyStateEnum
    notes: Optional[str] = None
    hospital_id: Optional[str] = None
    ambulance_id: Optional[str] = None


class GPSTelemetryUpdate(BaseSchema):
    lat: float
    lng: float
    speed: float = 0.0
    heading: float = 0.0
    accuracy: float = 5.0


class AmbulanceOut(BaseSchema):
    id: str
    user_id: str
    vehicle_number: str
    model_type: str
    hospital_id: Optional[str] = None
    status: str
    is_active: bool
    current_lat: float
    current_lng: float
    speed: float
    heading: float
    accuracy: float
    last_ping_at: datetime


class EmergencyRequestOut(BaseSchema):
    id: str
    patient_id: Optional[str] = None
    hospital_id: Optional[str] = None
    ambulance_id: Optional[str] = None
    caller_name: str
    caller_phone: str
    pickup_lat: float
    pickup_lng: float
    pickup_address: str
    state: str
    severity_level: str
    chief_complaint: str
    notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    ambulance: Optional[AmbulanceOut] = None
