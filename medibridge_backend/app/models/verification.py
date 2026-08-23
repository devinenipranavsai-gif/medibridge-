"""
Provider Verification Model
"""
import uuid
import enum
from datetime import datetime, timezone
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class VerificationStatusEnum(str, enum.Enum):
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    REJECTED = "REJECTED"
    SUSPENDED = "SUSPENDED"


class ProviderVerification(Base):
    __tablename__ = "provider_verifications"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    document_type = Column(String(100), nullable=False)  # MEDICAL_LICENSE, HOSPITAL_ACCREDITATION, PHARMACY_LICENSE
    document_number = Column(String(100), nullable=False)
    document_url = Column(String(500), nullable=True)
    
    status = Column(String(50), default=VerificationStatusEnum.PENDING.value, nullable=False, index=True)
    verified_by_user_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    review_notes = Column(Text, nullable=True)
    
    submitted_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    reviewed_at = Column(DateTime, nullable=True)

    # Relationships
    user = relationship("User", foreign_keys=[user_id], back_populates="verifications")
    reviewer = relationship("User", foreign_keys=[verified_by_user_id])
