"""
AI Clinical Triage Guidance Router
"""
from fastapi import APIRouter, Depends, status
from app.schemas.ai import AIChatRequest, AIChatResponse
from app.schemas.common import SuccessResponse
from app.services.ai_service import ai_service
from app.utils.helpers import success_envelope

router = APIRouter(prefix="/ai", tags=["AI Clinical Triage"])


@router.post("/chat", response_model=SuccessResponse[AIChatResponse], summary="AI Symptom Analysis & Clinical Routing")
async def chat_triage(req: AIChatRequest):
    """
    Submits user symptoms for AI clinical classification, intent resolution,
    specialty recommendation, and red-flag emergency detection.
    Strict medical disclaimers are always returned.
    """
    guidance = await ai_service.get_triage_guidance(
        message=req.message,
        patient_age=req.patient_age,
        patient_gender=req.patient_gender,
        known_conditions=req.known_conditions
    )
    return success_envelope(guidance, message="AI triage analysis completed")
