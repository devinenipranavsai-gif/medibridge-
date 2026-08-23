"""
Laboratory, Pharmacy, and Therapy Schemas
"""
from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import Field
from app.schemas.common import BaseSchema


class LabOut(BaseSchema):
    id: str
    user_id: str
    name: str
    address: str
    city: str
    phone: str
    accreditation: str
    verification_status: str
    catalog_json: Optional[str] = None


class LabBookingCreateRequest(BaseSchema):
    lab_id: str
    test_name: str
    sample_collection_type: str = "HOME_COLLECTION"
    scheduled_date: datetime


class LabBookingOut(BaseSchema):
    id: str
    patient_id: str
    lab_id: str
    test_name: str
    sample_collection_type: str
    price: float
    price_type: str
    status: str
    scheduled_date: datetime
    results_summary: Optional[str] = None
    report_url: Optional[str] = None
    created_at: datetime


class PharmacyOut(BaseSchema):
    id: str
    user_id: str
    name: str
    address: str
    city: str
    phone: str
    license_number: str
    inventory_json: Optional[str] = None


class PharmacyOrderCreateRequest(BaseSchema):
    pharmacy_id: str
    medical_record_id: Optional[str] = None
    items_json: str
    delivery_address: str


class PharmacyOrderOut(BaseSchema):
    id: str
    patient_id: str
    pharmacy_id: str
    medical_record_id: Optional[str] = None
    items_json: str
    total_amount: float
    status: str
    verified_by_pharmacist: bool
    delivery_address: str
    created_at: datetime


class TherapistOut(BaseSchema):
    id: str
    user_id: str
    license_number: str
    specialty_type: str
    city: str
    consultation_fee: float
    bio: Optional[str] = None
    is_available: bool


class TherapySessionCreateRequest(BaseSchema):
    therapist_id: str
    session_type: str = "IN_PERSON"
    scheduled_time: datetime
    duration_minutes: int = 45


class TherapySessionOut(BaseSchema):
    id: str
    patient_id: str
    therapist_id: str
    session_type: str
    scheduled_time: datetime
    duration_minutes: int
    status: str
    clinical_notes: Optional[str] = None
    created_at: datetime
