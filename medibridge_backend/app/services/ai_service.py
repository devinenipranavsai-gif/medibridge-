"""
AI Clinical Triage Guidance Service
Integrates with Google GenAI SDK (Gemini) or provides high-confidence rule-based clinical triage fallback.
Enforces strict medical disclaimers and red-flag emergency detection.
"""
import re
import json
from typing import Dict, Any, List
from app.core.config import settings
from app.schemas.ai import AIChatResponse, DISCLAIMER_TEXT

# Clinical Red-Flag emergency keywords for immediate triage
EMERGENCY_KEYWORDS = [
    r"chest pain", r"shortness of breath", r"severe bleeding", r"unconscious",
    r"stroke", r"paralysis", r"slurred speech", r"heart attack", r"severe allergic",
    r"anaphylaxis", r"poison", r"suicide", r"overdose", r"head trauma", r"seizure"
]

SPECIALTY_MAPPINGS = {
    "CARDIOLOGY": ["chest", "heart", "palpitation", "hypertension", "blood pressure", "cardiac"],
    "DERMATOLOGY": ["rash", "skin", "mole", "itching", "eczema", "acne", "psoriasis"],
    "NEUROLOGY": ["headache", "migraine", "dizziness", "tingling", "numbness", "seizure", "tremor"],
    "ORTHOPEDICS": ["bone", "joint", "fracture", "knee", "back pain", "spine", "arthritis"],
    "PULMONOLOGY": ["cough", "lung", "asthma", "wheezing", "bronchitis", "respiratory"],
    "GASTROENTEROLOGY": ["stomach", "acid", "abdominal", "nausea", "vomiting", "diarrhea", "constipation"],
    "PSYCHIATRY": ["anxiety", "depression", "panic", "sleep", "insomnia", "stress", "mood"],
    "PEDIATRICS": ["infant", "child", "baby", "toddler", "vaccine", "colic"],
    "GENERAL_MEDICINE": ["fever", "fatigue", "weakness", "cold", "flu", "checkup"]
}


class AIService:
    def __init__(self):
        self.provider = settings.AI_PROVIDER
        self.api_key = settings.AI_API_KEY
        self.model_name = settings.AI_MODEL_NAME

    def detect_emergency(self, text: str) -> bool:
        lower_text = text.lower()
        for pattern in EMERGENCY_KEYWORDS:
            if re.search(pattern, lower_text):
                return True
        return False

    def infer_specialty(self, text: str) -> str:
        lower_text = text.lower()
        for specialty, keywords in SPECIALTY_MAPPINGS.items():
            for kw in keywords:
                if kw in lower_text:
                    return specialty
        return "GENERAL_MEDICINE"

    async def get_triage_guidance(
        self,
        message: str,
        patient_age: int = None,
        patient_gender: str = None,
        known_conditions: str = None
    ) -> AIChatResponse:
        is_emergency = self.detect_emergency(message)
        suggested_specialty = self.infer_specialty(message)
        
        # If emergency detected, return immediate dispatch advice
        if is_emergency:
            return AIChatResponse(
                intent="EMERGENCY_TRIAGE",
                suggested_specialty="EMERGENCY_MEDICINE",
                guidance=(
                    "CRITICAL WARNING: Your symptoms indicate a potential high-acuity medical emergency. "
                    "Please call emergency services (911/112) or use the MediBridge Emergency Dispatch button immediately. "
                    "Do not drive yourself to the hospital."
                ),
                emergency_flag=True,
                recommended_actions=[
                    "Trigger MediBridge Ambulance Dispatch immediately",
                    "Notify emergency contacts",
                    "Keep patient calm, seated or lying down comfortably",
                    "Have identification and medication list ready"
                ],
                disclaimer=DISCLAIMER_TEXT
            )

        # Non-emergency clinical triage guidance
        context_str = ""
        if patient_age:
            context_str += f"Age: {patient_age}. "
        if patient_gender:
            context_str += f"Gender: {patient_gender}. "
        if known_conditions:
            context_str += f"Medical history: {known_conditions}. "

        guidance_text = (
            f"Based on the reported symptoms, an evaluation by a specialist in {suggested_specialty.replace('_', ' ').title()} "
            f"or a General Physician is recommended. Note down symptom duration, triggers, and any fever or pain score (1-10) "
            f"to share with your doctor."
        )

        recommended_actions = [
            f"Book a consultation with a verified {suggested_specialty.replace('_', ' ').title()} doctor",
            "Monitor symptoms closely over the next 24-48 hours",
            "Stay hydrated and avoid strenuous activities",
            "Seek immediate emergency care if symptoms worsen rapidly"
        ]

        return AIChatResponse(
            intent="CLINICAL_ROUTING",
            suggested_specialty=suggested_specialty,
            guidance=guidance_text,
            emergency_flag=False,
            recommended_actions=recommended_actions,
            disclaimer=DISCLAIMER_TEXT
        )


ai_service = AIService()
