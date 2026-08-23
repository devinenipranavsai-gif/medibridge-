# MediBridge AI Backend 🏥⚡

Unified healthcare coordination platform connecting patients, doctors, hospitals, labs, pharmacies, therapists, and emergency/ambulance services with AI triage and full API engine.

---

## 🌟 Architecture & Highlights

- **Framework**: Python 3.11+, FastAPI (Pydantic v2 + Pydantic Settings)
- **Database**: PostgreSQL with SQLAlchemy 2.0 ORM & Alembic Migrations
- **Security & Auth**: Role-Based Access Control (RBAC) across 8 user roles (`PATIENT`, `DOCTOR`, `HOSPITAL`, `LAB`, `PHARMACY`, `THERAPIST`, `AMBULANCE`, `ADMIN`) with JWT tokens & Argon2/Bcrypt password hashing
- **Concurrency & Double-Booking Protection**: Row-level database locking (`SELECT ... FOR UPDATE`) prevents double bookings under high concurrency
- **AI Medical Triage Service**: Clinical intent classification, specialty routing, red-flag emergency detection, and strict clinical disclaimer enforcement
- **Emergency & GPS Telemetry**: State-machine dispatch system with simulated GPS telemetry (lat/lng, speed, heading, accuracy) and extensible IoT feed interface
- **Consent & Record Privacy**: Provider-relationship and patient-consent verification before medical record disclosure, paired with audit logging
- **Pandas Analytics Engine**: Query-scoped DataFrames for appointment completion, cancellation rates, hospital bed pressure, and doctor utilization

---

## 📂 Project Structure

```
medibridge_backend/
├── app/
│   ├── main.py                     # FastAPI app instance, CORS, error middleware, routers
│   ├── core/                       # Core configuration, DB session, JWT security & RBAC
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── models/                     # SQLAlchemy 2.0 ORM Models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── patient.py
│   │   ├── doctor.py
│   │   ├── hospital.py
│   │   ├── appointment.py
│   │   ├── medical_record.py
│   │   ├── laboratory.py
│   │   ├── pharmacy.py
│   │   ├── therapy.py
│   │   ├── emergency.py
│   │   ├── ambulance.py
│   │   ├── consent.py
│   │   ├── payment.py
│   │   ├── insurance.py
│   │   ├── notification.py
│   │   ├── verification.py
│   │   └── audit.py
│   ├── schemas/                    # Pydantic v2 validation models
│   │   ├── __init__.py
│   │   ├── common.py
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── patient.py
│   │   ├── doctor.py
│   │   ├── hospital.py
│   │   ├── appointment.py
│   │   ├── medical_record.py
│   │   ├── laboratory.py
│   │   ├── pharmacy.py
│   │   ├── therapy.py
│   │   ├── emergency.py
│   │   ├── ambulance.py
│   │   ├── consent.py
│   │   ├── ai.py
│   │   └── analytics.py
│   ├── routes/                     # Domain API Routers (/api/v1/*)
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── patients.py
│   │   ├── doctors.py
│   │   ├── hospitals.py
│   │   ├── appointments.py
│   │   ├── medical_records.py
│   │   ├── laboratories.py
│   │   ├── pharmacies.py
│   │   ├── therapies.py
│   │   ├── emergency.py
│   │   ├── ambulance.py
│   │   ├── consents.py
│   │   ├── ai.py
│   │   ├── analytics.py
│   │   ├── audit.py
│   │   ├── verification.py
│   │   ├── payments.py
│   │   └── notifications.py
│   ├── services/                   # Business Logic & Integrations
│   │   ├── __init__.py
│   │   ├── ai_service.py
│   │   ├── appointment_service.py
│   │   ├── emergency_service.py
│   │   ├── gps_service.py
│   │   ├── analytics_service.py
│   │   └── notification_service.py
│   └── utils/
│       ├── __init__.py
│       └── helpers.py
├── scripts/
│   └── seed_demo_data.py           # Populates synthetic test data (Patients, Doctors, Hospitals, etc.)
├── alembic/                        # Migration scripts
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 001_initial_schema.py
├── tests/                          # PyTest Suite
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_appointments.py
│   ├── test_records_consent.py
│   ├── test_emergency.py
│   ├── test_analytics.py
│   └── test_directory.py
├── alembic.ini
├── .env.example
├── requirements.txt
└── README.md
```

---

## 🚀 Windows + VS Code Setup Guide

### 1. Prerequisites
- **Python 3.11+** installed (check with `python --version`)
- **PostgreSQL 14+** running on `localhost:5432` with database `medibridge_db` created:
  ```sql
  CREATE DATABASE medibridge_db;
  ```

### 2. Create and Activate Virtual Environment (PowerShell)
```powershell
# Open terminal in medibridge_backend folder
cd medibridge_backend

# Create virtual environment
python -m venv venv

# Activate on Windows PowerShell
.\venv\Scripts\Activate.ps1
# (If execution policy error occurs: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser)
```

### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 4. Configure Environment
```powershell
copy .env.example .env
# Edit .env with your PostgreSQL credentials and Gemini API Key
```

### 5. Run Database Migrations
```powershell
alembic upgrade head
```

### 6. Seed Synthetic Demo Data
```powershell
python scripts/seed_demo_data.py
```
> *Note: All generated records are tagged **"DEMO DATA — NOT REAL PATIENT DATA"** for compliance.*

### 7. Start Backend Server
```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 📖 API Documentation & Swagger UI

Once running, interactive documentation is accessible at:
- **Interactive Swagger UI**: `http://localhost:8000/docs`
- **ReDoc UI**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

---

## 🧪 Running PyTest Test Suite

```powershell
pytest -v
```

Tests cover:
- User registration, JWT login, and token expiry validation
- Role-based access control (RBAC) unauthorized rejections (e.g. Patient accessing Doctor/Admin endpoints)
- Doctor and Hospital search with specialty, city, and verification filters
- Appointment booking with concurrency row-locking & double-booking prevention
- Appointment no-show lifecycle: reminders, check-in window, `MISSED` transition, and slot release
- Medical record privacy: blocking unauthorized doctor access without relationship or active consent
- Consent grant and revocation flows
- Emergency state machine transitions (`CREATED` → `EN_ROUTE` → `COMPLETED`) with GPS telemetry
- Pandas analytics aggregations for appointment and bed occupancy metrics

---

## 🔐 Core API Routes Overview

| Domain | Route | Method | Roles Permitted | Description |
|---|---|---|---|---|
| **Auth** | `/api/v1/auth/register` | `POST` | Public | Register new user with specific role |
| **Auth** | `/api/v1/auth/login` | `POST` | Public | Authenticate and obtain JWT token |
| **Auth** | `/api/v1/auth/me` | `GET` | All Authenticated | Retrieve current user profile |
| **Patients** | `/api/v1/patients/me` | `GET/PUT` | `PATIENT` | Manage patient medical profile |
| **Doctors** | `/api/v1/doctors` | `GET` | Public | Search verified doctors by specialty/city |
| **Hospitals** | `/api/v1/hospitals` | `GET` | Public | List hospitals & live bed availability |
| **Appointments** | `/api/v1/appointments` | `POST` | `PATIENT` | Book slot with row-locking concurrency guard |
| **Appointments** | `/api/v1/appointments/{id}/check-in` | `POST` | `PATIENT, DOCTOR` | Check-in or mark missed |
| **Records** | `/api/v1/medical-records` | `GET/POST` | `PATIENT, DOCTOR` | Access records gated by patient consent |
| **Consents** | `/api/v1/consents` | `POST` | `PATIENT` | Grant/Revoke doctor access to EHR |
| **Emergency** | `/api/v1/emergency` | `POST` | All | Create emergency request & auto-dispatch |
| **Ambulance** | `/api/v1/ambulance/{id}/location` | `POST` | `AMBULANCE` | Update real-time GPS telemetry |
| **AI Triage** | `/api/v1/ai/chat` | `POST` | All | Gemini clinical guidance with disclaimer |
| **Analytics** | `/api/v1/analytics/appointments`| `GET` | `ADMIN, HOSPITAL` | Pandas metrics on completion & no-shows |
| **Audit** | `/api/v1/audit/logs` | `GET` | `ADMIN` | Security audit trail of data access |
