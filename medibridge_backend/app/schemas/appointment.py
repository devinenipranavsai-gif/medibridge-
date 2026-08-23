"""
Appointment Pydantic Schemas
"""
from datetime import datetime
from typing import Optional, List
from pydantic import Field
from app.schemas.common import BaseSchema
from app.models.appointment import AppointmentStatusEnum


class AppointmentCreateRequest(BaseSchema):
    doctor_id: str
    hospital_id: Optional[str] = None
    scheduled_time: datetime
    duration_minutes: int = Field(default=30, ge=15, le=120)
    reason: str = Field(..., min_length=3)
    notes: Optional[str] = None


class AppointmentRescheduleRequest(BaseSchema):
    new_scheduled_time: datetime
    reason: Optional[str] = None


class AppointmentCancelRequest(BaseSchema):
    cancellation_reason: str = Field(..., min_length=3)


class AppointmentEventHistoryOut(BaseSchema):
    id: str
    appointment_id: str
    previous_status: Optional[str] = None
    new_status: str
    changed_by_user_id: Optional[str] = None
    note: Optional[str] = None
    created_at: datetime


class AppointmentOut(BaseSchema):
    id: str
    patient_id: str
    doctor_id: str
    hospital_id: Optional[str] = None
    scheduled_time: datetime
    end_time: datetime
    status: str
    reason: str
    notes: Optional[str] = None
    cancellation_reason: Optional[str] = None
    checked_in_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    event_history: Optional[List[AppointmentEventHistoryOut]] = None
