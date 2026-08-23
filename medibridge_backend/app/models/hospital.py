"""
Hospital Model
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class Hospital(Base):
    __tablename__ = "hospitals"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False, index=True)
    address = Column(String(500), nullable=False)
    city = Column(String(100), nullable=False, index=True)
    state = Column(String(100), nullable=False)
    zip_code = Column(String(20), nullable=True)
    phone = Column(String(50), nullable=False)
    emergency_helpline = Column(String(50), nullable=False)
    
    # Bed metrics
    total_beds = Column(Integer, default=100, nullable=False)
    available_beds = Column(Integer, default=25, nullable=False)
    icu_available_beds = Column(Integer, default=5, nullable=False)
    
    # Source must be tracked: MANUAL_FEED, HL7_INTEGRATION, or UNKNOWN
    bed_status_source = Column(String(50), default="UNKNOWN", nullable=False)
    
    # Geo
    lat = Column(Float, default=37.7749, nullable=False)
    lng = Column(Float, default=-122.4194, nullable=False)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="hospital_profile")
    doctors = relationship("Doctor", back_populates="hospital")
    ambulances = relationship("Ambulance", back_populates="hospital")
    emergency_requests = relationship("EmergencyRequest", back_populates="hospital")
