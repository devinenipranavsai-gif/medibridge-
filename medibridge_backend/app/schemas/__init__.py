"""
Pydantic Schemas Registry for MediBridge AI
"""
from app.schemas.common import BaseSchema, SuccessResponse, ErrorResponse, Token, TokenPayload
from app.schemas.auth import UserRegisterRequest, UserLoginRequest, UserOut, PatientProfileUpdate, PatientOut
from app.schemas.doctor import DoctorCreateRequest, DoctorOut, HospitalCreateRequest, HospitalOut
from app.schemas.appointment import (
    AppointmentCreateRequest, AppointmentRescheduleRequest, AppointmentCancelRequest,
    AppointmentOut, AppointmentEventHistoryOut
)
from app.schemas.medical_record import MedicalRecordCreateRequest, MedicalRecordOut, ConsentGrantRequest, ConsentRevokeRequest, ConsentOut
from app.schemas.emergency import EmergencyCreateRequest, EmergencyStatusUpdateRequest, GPSTelemetryUpdate, AmbulanceOut, EmergencyRequestOut
from app.schemas.laboratory import (
    LabOut, LabBookingCreateRequest, LabBookingOut,
    PharmacyOut, PharmacyOrderCreateRequest, PharmacyOrderOut,
    TherapistOut, TherapySessionCreateRequest, TherapySessionOut
)
from app.schemas.ai import (
    AIChatRequest, AIChatResponse, DISCLAIMER_TEXT,
    AppointmentAnalyticsOut, DoctorUtilizationAnalyticsOut, EmergencyHospitalAnalyticsOut
)

__all__ = [
    "BaseSchema", "SuccessResponse", "ErrorResponse", "Token", "TokenPayload",
    "UserRegisterRequest", "UserLoginRequest", "UserOut", "PatientProfileUpdate", "PatientOut",
    "DoctorCreateRequest", "DoctorOut", "HospitalCreateRequest", "HospitalOut",
    "AppointmentCreateRequest", "AppointmentRescheduleRequest", "AppointmentCancelRequest",
    "AppointmentOut", "AppointmentEventHistoryOut",
    "MedicalRecordCreateRequest", "MedicalRecordOut", "ConsentGrantRequest", "ConsentRevokeRequest", "ConsentOut",
    "EmergencyCreateRequest", "EmergencyStatusUpdateRequest", "GPSTelemetryUpdate", "AmbulanceOut", "EmergencyRequestOut",
    "LabOut", "LabBookingCreateRequest", "LabBookingOut",
    "PharmacyOut", "PharmacyOrderCreateRequest", "PharmacyOrderOut",
    "TherapistOut", "TherapySessionCreateRequest", "TherapySessionOut",
    "AIChatRequest", "AIChatResponse", "DISCLAIMER_TEXT",
    "AppointmentAnalyticsOut", "DoctorUtilizationAnalyticsOut", "EmergencyHospitalAnalyticsOut"
]
