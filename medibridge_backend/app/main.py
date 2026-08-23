"""
FastAPI Application Entry Point
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.config import settings
from app.core.database import engine, Base
from app.utils.helpers import error_envelope

# Import Routers
from app.routes.auth import router as auth_router
from app.routes.patients import router as patients_router
from app.routes.doctors import doctors_router, hospitals_router
from app.routes.appointments import router as appointments_router
from app.routes.medical_records import router as medical_records_router
from app.routes.consents import router as consents_router
from app.routes.emergency import router as emergency_router
from app.routes.laboratories import labs_router, pharmacy_router, therapy_router
from app.routes.ai import router as ai_router
from app.routes.analytics import router as analytics_router
from app.routes.audit import router as audit_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Ensure tables exist on startup (or via Alembic in production)
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="MediBridge AI Backend API",
    description=(
        "Comprehensive healthcare coordination backend connecting patients, doctors, hospitals, "
        "laboratories, pharmacies, therapists, and emergency/ambulance services with AI medical triage, "
        "concurrency-safe appointment booking, consent-gated EHR access, and real-time GPS telemetry."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global Exception Handlers for Uniform Error Envelope
@app.exception_handler(StarletteHTTPException)
async def custom_http_exception_handler(request: Request, exc: StarletteHTTPException):
    code_map = {
        400: "BAD_REQUEST",
        401: "UNAUTHORIZED",
        403: "FORBIDDEN",
        404: "NOT_FOUND",
        409: "CONFLICT",
        422: "UNPROCESSABLE_ENTITY",
        429: "RATE_LIMITED",
        500: "INTERNAL_SERVER_ERROR"
    }
    error_code = code_map.get(exc.status_code, "REQUEST_ERROR")
    return JSONResponse(
        status_code=exc.status_code,
        content=error_envelope(message=str(exc.detail), error_code=error_code)
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=error_envelope(
            message="Request validation failed. Check field types and required properties.",
            error_code="VALIDATION_ERROR",
            details=exc.errors()
        )
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error_envelope(
            message="An unexpected internal server error occurred.",
            error_code="INTERNAL_SERVER_ERROR"
        )
    )


# Health Check
@app.get("/health", tags=["Health & System"])
def health_check():
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        "ai_provider": settings.AI_PROVIDER
    }


# Register all API v1 Routers
api_v1_prefix = "/api/v1"
app.include_router(auth_router, prefix=api_v1_prefix)
app.include_router(patients_router, prefix=api_v1_prefix)
app.include_router(doctors_router, prefix=api_v1_prefix)
app.include_router(hospitals_router, prefix=api_v1_prefix)
app.include_router(appointments_router, prefix=api_v1_prefix)
app.include_router(medical_records_router, prefix=api_v1_prefix)
app.include_router(consents_router, prefix=api_v1_prefix)
app.include_router(emergency_router, prefix=api_v1_prefix)
app.include_router(labs_router, prefix=api_v1_prefix)
app.include_router(pharmacy_router, prefix=api_v1_prefix)
app.include_router(therapy_router, prefix=api_v1_prefix)
app.include_router(ai_router, prefix=api_v1_prefix)
app.include_router(analytics_router, prefix=api_v1_prefix)
app.include_router(audit_router, prefix=api_v1_prefix)
