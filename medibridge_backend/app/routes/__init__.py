"""
API Routers Registry
"""
from app.routes.auth import router as auth_router
from app.routes.patients import router as patients_router
from app.routes.doctors import doctors_router, hospitals_router
from app.routes.appointments import router as appointments_router
from app.routes.medical_records import router as medical_records_router
from app.routes.consents import router as consents_router
from app.routes.emergency import router as emergency_router
from app.routes.laboratories import labs_router, pharmacy_router, therapy_router
from app.routes.ai import router as ai_router
from app.routes.analytics import router as analytics_router
from app.routes.audit import router as audit_router

__all__ = [
    "auth_router", "patients_router", "doctors_router", "hospitals_router",
    "appointments_router", "medical_records_router", "consents_router",
    "emergency_router", "labs_router", "pharmacy_router", "therapy_router",
    "ai_router", "analytics_router", "audit_router"
]
