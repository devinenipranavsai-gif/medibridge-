"""
Therapy and Rehabilitation Models
"""
import uuid
import enum
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, Boolean, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class TherapySpecialtyEnum(str, enum.Enum):
    PHYSIOTHERAPY = "PHYSIOTHERAPY"
    REHABILITATION = "REHABILITATION"
    SPEECH_THERAPY = "SPEECH_THERAPY"
    MENTAL_HEALTH = "MENTAL_HEALTH"
    NUTRITION = "NUTRITION"


class Therapist(Base):
    __tablename__ = "therapists"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    license_number = Column(String(100), unique=True, nullable=False)
    specialty_type = Column(String(50), default=TherapySpecialtyEnum.PHYSIOTHERAPY.value, nullable=False, index=True)
    city = Column(String(100), nullable=False, index=True)
    consultation_fee = Column(Float, default=60.0, nullable=False)
    bio = Column(Text, nullable=True)
    is_available = Column(Boolean, default=True, nullable=False)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="therapist_profile")
    sessions = relationship("TherapySession", back_populates="therapist", cascade="all, delete-orphan")


class TherapySession(Base):
    __tablename__ = "therapy_sessions"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    patient_id = Column(String(36), ForeignKey("patients.id", ondelete="CASCADE"), nullable=False, index=True)
    therapist_id = Column(String(36), ForeignKey("therapists.id", ondelete="CASCADE"), nullable=False, index=True)
    
    session_type = Column(String(50), default="IN_PERSON", nullable=False)  # IN_PERSON, VIRTUAL
    scheduled_time = Column(DateTime, nullable=False)
    duration_minutes = Column(Integer, default=45, nullable=False)
    
    status = Column(String(50), default="SCHEDULED", nullable=False)  # SCHEDULED, COMPLETED, CANCELLED
    clinical_notes = Column(Text, nullable=True)
    exercises_assigned = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    therapist = relationship("Therapist", back_populates="sessions")
