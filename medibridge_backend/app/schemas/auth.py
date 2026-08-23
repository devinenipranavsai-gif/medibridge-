"""
Auth and User Pydantic Schemas
"""
from datetime import datetime
from typing import Optional, List
from pydantic import EmailStr, Field
from app.schemas.common import BaseSchema
from app.core.security import UserRoleEnum


class UserRegisterRequest(BaseSchema):
    email: EmailStr
    password: str = Field(..., min_length=8, description="Password min length 8 characters")
    full_name: str = Field(..., min_length=2)
    role: UserRoleEnum = Field(default=UserRoleEnum.PATIENT)
    phone: Optional[str] = None


class UserLoginRequest(BaseSchema):
    email: EmailStr
    password: str


class UserOut(BaseSchema):
    id: str
    email: EmailStr
    full_name: str
    role: str
    phone: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime


class PatientProfileUpdate(BaseSchema):
    date_of_birth: Optional[str] = None
    gender: Optional[str] = None
    blood_group: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    address: Optional[str] = None
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None


class PatientOut(BaseSchema):
    id: str
    user_id: str
    date_of_birth: Optional[str] = None
    gender: Optional[str] = None
    blood_group: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    address: Optional[str] = None
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None
    created_at: datetime
    user: Optional[UserOut] = None
