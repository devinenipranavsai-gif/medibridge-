"""
Pharmacy and Prescription Dispensation Models
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Boolean, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class Pharmacy(Base):
    __tablename__ = "pharmacies"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False, index=True)
    address = Column(String(500), nullable=False)
    city = Column(String(100), nullable=False, index=True)
    phone = Column(String(50), nullable=False)
    license_number = Column(String(100), unique=True, nullable=False)
    
    # Inventory JSON string
    inventory_json = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="pharmacy_profile")
    orders = relationship("PharmacyOrder", back_populates="pharmacy", cascade="all, delete-orphan")


class PharmacyOrder(Base):
    __tablename__ = "pharmacy_orders"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    patient_id = Column(String(36), ForeignKey("patients.id", ondelete="CASCADE"), nullable=False, index=True)
    pharmacy_id = Column(String(36), ForeignKey("pharmacies.id", ondelete="CASCADE"), nullable=False, index=True)
    medical_record_id = Column(String(36), ForeignKey("medical_records.id", ondelete="SET NULL"), nullable=True)
    
    items_json = Column(Text, nullable=False)  # [{medication: str, dosage: str, qty: int, price: float}]
    total_amount = Column(Float, default=0.0, nullable=False)
    status = Column(String(50), default="PENDING_VERIFICATION", nullable=False)  # PENDING_VERIFICATION, VERIFIED, DISPATCHED, DELIVERED, CANCELLED
    
    # Strict prescription verification flag (never auto-substitutes)
    verified_by_pharmacist = Column(Boolean, default=False, nullable=False)
    pharmacist_notes = Column(Text, nullable=True)
    
    delivery_address = Column(String(500), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    pharmacy = relationship("Pharmacy", back_populates="orders")
