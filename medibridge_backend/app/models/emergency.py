"""
Emergency Request and Ambulance Models with Simulated GPS Telemetry
"""
import uuid
import enum
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, Boolean, DateTime, Text, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class EmergencyStateEnum(str, enum.Enum):
    CREATED = "CREATED"
    SEARCHING = "SEARCHING"
    HOSPITAL_SELECTED = "HOSPITAL_SELECTED"
    AMBULANCE_REQUESTED = "AMBULANCE_REQUESTED"
    AMBULANCE_ASSIGNED = "AMBULANCE_ASSIGNED"
    EN_ROUTE = "EN_ROUTE"
    ARRIVED = "ARRIVED"
    PATIENT_PICKED_UP = "PATIENT_PICKED_UP"
    AT_HOSPITAL = "AT_HOSPITAL"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class AmbulanceStatusEnum(str, enum.Enum):
    AVAILABLE = "AVAILABLE"
    DISPATCHED = "DISPATCHED"
    ON_SCENE = "ON_SCENE"
    TRANSPORTING = "TRANSPORTING"
    MAINTENANCE = "MAINTENANCE"


class Ambulance(Base):
    __tablename__ = "ambulances"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    vehicle_number = Column(String(50), unique=True, nullable=False, index=True)
    model_type = Column(String(50), default="ALS_ADVANCED", nullable=False)  # ALS, BLS, Critical Care
    hospital_id = Column(String(36), ForeignKey("hospitals.id", ondelete="SET NULL"), nullable=True, index=True)
    
    status = Column(String(50), default=AmbulanceStatusEnum.AVAILABLE.value, nullable=False, index=True)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Telemetry
    current_lat = Column(Float, default=37.7749, nullable=False)
    current_lng = Column(Float, default=-122.4194, nullable=False)
    speed = Column(Float, default=0.0, nullable=False)  # km/h
    heading = Column(Float, default=0.0, nullable=False)  # degrees 0-360
    accuracy = Column(Float, default=5.0, nullable=False)  # meters
    last_ping_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="ambulance_profile")
    hospital = relationship("Hospital", back_populates="ambulances")
    emergency_requests = relationship("EmergencyRequest", back_populates="ambulance")
    telemetry_logs = relationship("GPSTelemetryLog", back_populates="ambulance", cascade="all, delete-orphan")


class EmergencyRequest(Base):
    __tablename__ = "emergency_requests"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    patient_id = Column(String(36), ForeignKey("patients.id", ondelete="SET NULL"), nullable=True, index=True)
    hospital_id = Column(String(36), ForeignKey("hospitals.id", ondelete="SET NULL"), nullable=True, index=True)
    ambulance_id = Column(String(36), ForeignKey("ambulances.id", ondelete="SET NULL"), nullable=True, index=True)
    
    caller_name = Column(String(255), nullable=False)
    caller_phone = Column(String(50), nullable=False)
    
    # Geographic location of emergency
    pickup_lat = Column(Float, nullable=False)
    pickup_lng = Column(Float, nullable=False)
    pickup_address = Column(String(500), nullable=False)
    
    state = Column(String(50), default=EmergencyStateEnum.CREATED.value, nullable=False, index=True)
    severity_level = Column(String(50), default="HIGH", nullable=False)  # CRITICAL, HIGH, MEDIUM
    chief_complaint = Column(Text, nullable=False)
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    patient = relationship("Patient", back_populates="emergency_requests")
    hospital = relationship("Hospital", back_populates="emergency_requests")
    ambulance = relationship("Ambulance", back_populates="emergency_requests")


class GPSTelemetryLog(Base):
    __tablename__ = "gps_telemetry_logs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    ambulance_id = Column(String(36), ForeignKey("ambulances.id", ondelete="CASCADE"), nullable=False, index=True)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    speed = Column(Float, default=0.0, nullable=False)
    heading = Column(Float, default=0.0, nullable=False)
    accuracy = Column(Float, default=5.0, nullable=False)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)

    # Relationships
    ambulance = relationship("Ambulance", back_populates="telemetry_logs")
