"""
Laboratory and Diagnostic Reports Models
"""
import uuid
import enum
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class PriceStatusEnum(str, enum.Enum):
    VERIFIED = "VERIFIED"
    ESTIMATED = "ESTIMATED"
    UNKNOWN = "UNKNOWN"


class Laboratory(Base):
    __tablename__ = "laboratories"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False, index=True)
    address = Column(String(500), nullable=False)
    city = Column(String(100), nullable=False, index=True)
    phone = Column(String(50), nullable=False)
    accreditation = Column(String(100), default="ISO-15189", nullable=False)
    
    # Test catalog JSON structure with test names, turnaround times, and verified prices
    catalog_json = Column(Text, nullable=True)
    verification_status = Column(String(50), default="VERIFIED", nullable=False)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="lab_profile")
    bookings = relationship("LabBooking", back_populates="lab", cascade="all, delete-orphan")


class LabBooking(Base):
    __tablename__ = "lab_bookings"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    patient_id = Column(String(36), ForeignKey("patients.id", ondelete="CASCADE"), nullable=False, index=True)
    lab_id = Column(String(36), ForeignKey("laboratories.id", ondelete="CASCADE"), nullable=False, index=True)
    
    test_name = Column(String(255), nullable=False, index=True)
    sample_collection_type = Column(String(50), default="HOME_COLLECTION", nullable=False)  # HOME_COLLECTION, WALK_IN
    
    price = Column(Float, nullable=False)
    price_type = Column(String(50), default=PriceStatusEnum.VERIFIED.value, nullable=False)
    
    status = Column(String(50), default="BOOKED", nullable=False)  # BOOKED, SAMPLE_COLLECTED, PROCESSING, COMPLETED, CANCELLED
    scheduled_date = Column(DateTime, nullable=False)
    results_summary = Column(Text, nullable=True)
    report_url = Column(String(500), nullable=True)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    lab = relationship("Laboratory", back_populates="bookings")
