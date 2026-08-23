"""
PyTest Test Configuration and Fixtures
Sets up SQLite in-memory / file database and TestClient.
"""
import pytest
from datetime import datetime, timedelta, timezone, date
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.database import Base, get_db
from app.core.security import get_password_hash, create_access_token, UserRoleEnum
from app.models.user import User
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.hospital import Hospital
from app.models.appointment import Appointment, AppointmentStatusEnum
from app.models.medical_record import MedicalRecord, RecordTypeEnum
from app.models.consent import Consent, ConsentStatusEnum
from app.models.emergency import Ambulance, EmergencyRequest

# In-memory test database
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def test_users(db_session):
    """Creates a patient, doctor, hospital, and admin user with access tokens."""
    pw_hash = get_password_hash("TestPassword123!")

    # 1. Patient
    patient_user = User(
        email="patient@test.com",
        hashed_password=pw_hash,
        full_name="Jane Doe [DEMO DATA]",
        role=UserRoleEnum.PATIENT.value,
        phone="+1-555-1111",
        is_active=True
    )
    db_session.add(patient_user)
    db_session.flush()

    patient_profile = Patient(
        user_id=patient_user.id,
        date_of_birth=date(1990, 5, 20),
        blood_group="O_POSITIVE",
        allergies="None [DEMO DATA]"
    )
    db_session.add(patient_profile)

    # 2. Hospital
    hosp_user = User(
        email="hospital@test.com",
        hashed_password=pw_hash,
        full_name="St. Mary Hospital Admin [DEMO DATA]",
        role=UserRoleEnum.HOSPITAL.value,
        phone="+1-555-2222"
    )
    db_session.add(hosp_user)
    db_session.flush()

    hospital = Hospital(
        user_id=hosp_user.id,
        name="St. Mary Hospital [DEMO DATA]",
        address="100 Health Ave",
        city="Metropolis",
        state="NY",
        phone="+1-555-2222",
        emergency_helpline="+1-555-0911",
        total_beds=50,
        available_beds=15,
        icu_available_beds=3,
        bed_status_source="MANUAL_FEED"
    )
    db_session.add(hospital)
    db_session.flush()

    # 3. Doctor
    doctor_user = User(
        email="doctor@test.com",
        hashed_password=pw_hash,
        full_name="Dr. Alex Smith [DEMO DATA]",
        role=UserRoleEnum.DOCTOR.value,
        phone="+1-555-3333"
    )
    db_session.add(doctor_user)
    db_session.flush()

    doctor = Doctor(
        user_id=doctor_user.id,
        license_number="MD-TEST-9901",
        specialty="CARDIOLOGY",
        hospital_id=hospital.id,
        city="Metropolis",
        consultation_fee=100.0,
        verification_status="VERIFIED",
        is_available=True
    )
    db_session.add(doctor)

    # 4. Another Doctor (Unrelated)
    other_doc_user = User(
        email="otherdoctor@test.com",
        hashed_password=pw_hash,
        full_name="Dr. Stranger [DEMO DATA]",
        role=UserRoleEnum.DOCTOR.value
    )
    db_session.add(other_doc_user)
    db_session.flush()

    other_doc = Doctor(
        user_id=other_doc_user.id,
        license_number="MD-TEST-8802",
        specialty="DERMATOLOGY",
        city="Gotham",
        verification_status="VERIFIED"
    )
    db_session.add(other_doc)

    # 5. Admin
    admin_user = User(
        email="admin@test.com",
        hashed_password=pw_hash,
        full_name="Global Admin [DEMO DATA]",
        role=UserRoleEnum.ADMIN.value
    )
    db_session.add(admin_user)
    db_session.commit()

    # Generate Tokens
    patient_token = create_access_token({"sub": patient_user.id, "role": patient_user.role, "email": patient_user.email})
    doctor_token = create_access_token({"sub": doctor_user.id, "role": doctor_user.role, "email": doctor_user.email})
    other_doc_token = create_access_token({"sub": other_doc_user.id, "role": other_doc_user.role, "email": other_doc_user.email})
    admin_token = create_access_token({"sub": admin_user.id, "role": admin_user.role, "email": admin_user.email})

    return {
        "patient_user": patient_user,
        "patient_profile": patient_profile,
        "doctor_user": doctor_user,
        "doctor_profile": doctor,
        "other_doc_user": other_doc_user,
        "other_doc_profile": other_doc,
        "hospital": hospital,
        "admin_user": admin_user,
        "patient_token": patient_token,
        "doctor_token": doctor_token,
        "other_doc_token": other_doc_token,
        "admin_token": admin_token
    }
