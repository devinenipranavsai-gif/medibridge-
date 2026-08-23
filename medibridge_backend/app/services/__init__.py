"""
Services Registry for MediBridge AI
"""
from app.services.ai_service import ai_service, AIService
from app.services.appointment_service import appointment_service, AppointmentService
from app.services.emergency_service import emergency_service, EmergencyService
from app.services.gps_service import gps_service, GPSService
from app.services.analytics_service import analytics_service, AnalyticsService
from app.services.notification_service import notification_service, NotificationService

__all__ = [
    "ai_service", "AIService",
    "appointment_service", "AppointmentService",
    "emergency_service", "EmergencyService",
    "gps_service", "GPSService",
    "analytics_service", "AnalyticsService",
    "notification_service", "NotificationService"
]
