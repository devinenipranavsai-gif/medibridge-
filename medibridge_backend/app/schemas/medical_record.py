"""
Medical Record and Consent Pydantic Schemas
"""
from datetime import datetime
from typing import Optional, List
from pydantic import Field
from app.schemas.common import BaseSchema
from app.models.medical_record import RecordTypeEnum
from app.models.consent import ConsentStatusEnum


class MedicalRecordCreateRequest(BaseSchema):
    patient_id: str
    record_type: RecordTypeEnum = RecordTypeEnum.CONSULTATION
    title: str = Field(..., min_length=3)
    description: str = Field(..., min_length=5)
    diagnosis_codes: Optional[str] = None
    prescription_data: Optional[str] = None
    file_url: Optional[str] = None


class MedicalRecordOut(BaseSchema):
    id: str
    patient_id: str
    created_by_doctor_id: Optional[str] = None
    record_type: str
    title: str
    description: str
    diagnosis_codes: Optional[str] = None
    prescription_data: Optional[str] = None
    file_url: Optional[str] = None
    created_at: datetime


class ConsentGrantRequest(BaseSchema):
    provider_user_id: str
    purpose: str = Field(..., min_length=3, description="Purpose of data access")
    data_scope: str = Field(default="ALL_RECORDS")
    expires_in_days: Optional[int] = Field(default=30, ge=1, le=365)


class ConsentRevokeRequest(BaseSchema):
    revocation_reason: Optional[str] = None


class ConsentOut(BaseSchema):
    id: str
    patient_id: str
    provider_user_id: str
    purpose: str
    data_scope: str
    granted_at: datetime
    expires_at: Optional[datetime] = None
    status: str
    revoked_at: Optional[datetime] = None
    revocation_reason: Optional[str] = None
    created_at: datetime
