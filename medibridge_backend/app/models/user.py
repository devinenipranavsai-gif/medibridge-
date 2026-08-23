"""
User and Base Models
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Boolean, DateTime, Enum as SAEnum, Index
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.security import UserRoleEnum


def generate_uuid() -> str:
    return str(uuid.uuid4())


class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=generate_uuid, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False, default=UserRoleEnum.PATIENT.value, index=True)
    phone = Column(String(50), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    patient_profile = relationship("Patient", back_populates="user", uselist=False, cascade="all, delete-orphan")
    doctor_profile = relationship("Doctor", back_populates="user", uselist=False, cascade="all, delete-orphan")
    hospital_profile = relationship("Hospital", back_populates="user", uselist=False, cascade="all, delete-orphan")
    lab_profile = relationship("Laboratory", back_populates="user", uselist=False, cascade="all, delete-orphan")
    pharmacy_profile = relationship("Pharmacy", back_populates="user", uselist=False, cascade="all, delete-orphan")
    therapist_profile = relationship("Therapist", back_populates="user", uselist=False, cascade="all, delete-orphan")
    ambulance_profile = relationship("Ambulance", back_populates="user", uselist=False, cascade="all, delete-orphan")
    verifications = relationship("ProviderVerification", back_populates="user", cascade="all, delete-orphan")
    audit_logs = relationship("AuditLog", back_populates="user", cascade="all, delete-orphan")
