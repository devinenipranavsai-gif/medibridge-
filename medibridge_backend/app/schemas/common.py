"""
Common and Shared Pydantic v2 Schemas
"""
from typing import Any, Optional, Generic, TypeVar, List, Dict
from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class SuccessResponse(BaseSchema, Generic[T]):
    success: bool = True
    message: str = "Operation completed successfully"
    data: T
    meta: Optional[Dict[str, Any]] = None


class ErrorResponse(BaseSchema):
    success: bool = False
    message: str
    error_code: str = "GENERIC_ERROR"
    details: Optional[Any] = None


class Token(BaseSchema):
    access_token: str
    token_type: str = "bearer"
    expires_in_minutes: int = 1440
    user_id: str
    email: str
    role: str
    full_name: str


class TokenPayload(BaseSchema):
    sub: Optional[str] = None
    role: Optional[str] = None
    exp: Optional[int] = None
