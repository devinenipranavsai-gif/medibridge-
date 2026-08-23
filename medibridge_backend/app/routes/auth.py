"""
Authentication and User Registration Router
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import (
    get_password_hash, verify_password, create_access_token,
    get_current_user, UserRoleEnum
)
from app.models.user import User
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.hospital import Hospital
from app.models.laboratory import Laboratory
from app.models.pharmacy import Pharmacy
from app.models.therapy import Therapist
from app.models.emergency import Ambulance
from app.models.audit import AuditLog, AuditActionEnum
from app.schemas.auth import UserRegisterRequest, UserLoginRequest, UserOut, PatientProfileUpdate, PatientOut
from app.schemas.common import Token, SuccessResponse
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/auth", tags=["Authentication & Profile"])


@router.post("/register", response_model=SuccessResponse[UserOut], status_code=status.HTTP_201_CREATED, summary="Register new user")
def register_user(req: UserRegisterRequest, db: Session = Depends(get_db)):
    """Registers a new user and provisions default role-specific profiles."""
    existing = db.query(User).filter(User.email == req.email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with this email already exists")

    hashed_pw = get_password_hash(req.password)
    user = User(
        email=req.email,
        hashed_password=hashed_pw,
        full_name=req.full_name,
        role=req.role.value,
        phone=req.phone,
        is_active=True
    )
    db.add(user)
    db.flush()

    # Automatically provision profile stub based on role
    if req.role == UserRoleEnum.PATIENT:
        patient = Patient(user_id=user.id)
        db.add(patient)
    elif req.role == UserRoleEnum.DOCTOR:
        doctor = Doctor(
            user_id=user.id,
            license_number=f"MD-{user.id[:8].upper()}",
            specialty="GENERAL_MEDICINE",
            city="Metropolis"
        )
        db.add(doctor)

    # Audit log
    audit = AuditLog(
        user_id=user.id,
        action=AuditActionEnum.LOGIN.value,
        details=f"User registered with role {user.role}"
    )
    db.add(audit)
    db.commit()
    db.refresh(user)

    return success_envelope(UserOut.model_validate(user), message="User registered successfully")


@router.post("/login", response_model=SuccessResponse[Token], summary="Authenticate user & obtain JWT")
def login_user(req: UserLoginRequest, db: Session = Depends(get_db)):
    """Authenticates email and password, returning JWT access token."""
    user = db.query(User).filter(User.email == req.email).first()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Account is deactivated")

    access_token = create_access_token(data={"sub": user.id, "role": user.role, "email": user.email})

    # Record login audit
    audit = AuditLog(
        user_id=user.id,
        action=AuditActionEnum.LOGIN.value,
        details="User logged in via password authentication"
    )
    db.add(audit)
    db.commit()

    token_data = Token(
        access_token=access_token,
        token_type="bearer",
        expires_in_minutes=1440,
        user_id=user.id,
        email=user.email,
        role=user.role,
        full_name=user.full_name
    )
    return success_envelope(token_data, message="Authentication successful")


@router.get("/me", response_model=SuccessResponse[UserOut], summary="Get current logged in user")
def get_me(current_user: User = Depends(get_current_user)):
    """Returns profile information for the authenticated token."""
    return success_envelope(UserOut.model_validate(current_user), message="Retrieved current user profile")
