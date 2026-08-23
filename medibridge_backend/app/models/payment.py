"""
Payment, Insurance, and Notification Models
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Boolean, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), default="USD", nullable=False)
    purpose = Column(String(100), nullable=False)  # APPOINTMENT, PHARMACY, LAB, EMERGENCY
    reference_id = Column(String(100), nullable=True)
    status = Column(String(50), default="COMPLETED", nullable=False)  # PENDING, COMPLETED, REFUNDED, FAILED
    payment_method = Column(String(50), default="CARD", nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class Insurance(Base):
    __tablename__ = "insurance_policies"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    patient_id = Column(String(36), ForeignKey("patients.id", ondelete="CASCADE"), nullable=False, index=True)
    provider_name = Column(String(255), nullable=False)
    policy_number = Column(String(100), nullable=False, index=True)
    coverage_type = Column(String(100), default="COMPREHENSIVE", nullable=False)
    copay_amount = Column(Float, default=20.0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    valid_until = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    channel = Column(String(50), default="IN_APP", nullable=False)  # IN_APP, SMS, EMAIL, PUSH
    is_read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
