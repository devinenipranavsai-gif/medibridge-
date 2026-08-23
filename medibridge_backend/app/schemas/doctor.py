"""
Doctor and Hospital Pydantic Schemas
"""
from datetime import datetime
from typing import Optional, List
from pydantic import Field
from app.schemas.common import BaseSchema
from app.schemas.auth import UserOut


class DoctorCreateRequest(BaseSchema):
    license_number: str
    specialty: str
    hospital_id: Optional[str] = None
    city: str
    consultation_fee: float = Field(default=50.0, ge=0.0)
    bio: Optional[str] = None
    years_experience: int = Field(default=1, ge=0)
    is_available: bool = True


class DoctorOut(BaseSchema):
    id: str
    user_id: str
    license_number: str
    specialty: str
    hospital_id: Optional[str] = None
    city: str
    consultation_fee: float
    bio: Optional[str] = None
    years_experience: int
    is_available: bool
    verification_status: str
    created_at: datetime
    user: Optional[UserOut] = None


class HospitalCreateRequest(BaseSchema):
    name: str
    address: str
    city: str
    state: str
    zip_code: Optional[str] = None
    phone: str
    emergency_helpline: str
    total_beds: int = Field(default=100, ge=1)
    available_beds: int = Field(default=10, ge=0)
    icu_available_beds: int = Field(default=2, ge=0)
    bed_status_source: str = "MANUAL_FEED"  # MANUAL_FEED, HL7_INTEGRATION, UNKNOWN
    lat: float = 37.7749
    lng: float = -122.4194


class HospitalOut(BaseSchema):
    id: str
    user_id: str
    name: str
    address: str
    city: str
    state: str
    zip_code: Optional[str] = None
    phone: str
    emergency_helpline: str
    total_beds: int
    available_beds: int
    icu_available_beds: int
    bed_status_source: str
    lat: float
    lng: float
    created_at: datetime
