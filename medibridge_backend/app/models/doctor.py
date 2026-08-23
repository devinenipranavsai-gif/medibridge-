"""
Doctor Model
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Integer, Float, Boolean, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    license_number = Column(String(100), unique=True, nullable=False, index=True)
    specialty = Column(String(100), nullable=False, index=True)
    hospital_id = Column(String(36), ForeignKey("hospitals.id", ondelete="SET NULL"), nullable=True, index=True)
    city = Column(String(100), nullable=False, index=True)
    consultation_fee = Column(Float, default=50.0, nullable=False)
    bio = Column(Text, nullable=True)
    years_experience = Column(Integer, default=5, nullable=False)
    is_available = Column(Boolean, default=True, nullable=False, index=True)
    
    # Verification status reflecting actual verification record: PENDING, VERIFIED, REJECTED
    verification_status = Column(String(50), default="PENDING", nullable=False, index=True)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="doctor_profile")
    hospital = relationship("Hospital", back_populates="doctors")
    appointments = relationship("Appointment", back_populates="doctor")
    authored_records = relationship("MedicalRecord", back_populates="doctor")
