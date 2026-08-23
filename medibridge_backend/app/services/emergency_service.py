"""
Emergency Request and Ambulance Dispatch State Machine Service
"""
from datetime import datetime, timezone
import math
from typing import Optional, List, Tuple
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.emergency import (
    EmergencyRequest, Ambulance, GPSTelemetryLog,
    EmergencyStateEnum, AmbulanceStatusEnum
)
from app.models.hospital import Hospital
from app.models.audit import AuditLog, AuditActionEnum


class EmergencyService:
    @staticmethod
    def calculate_distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Haversine formula to compute distance between geo-coordinates."""
        R = 6371.0  # Earth radius in km
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = (
            math.sin(dlat / 2) ** 2
            + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
        )
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return R * c

    @classmethod
    def find_nearest_hospital_and_ambulance(
        cls, db: Session, pickup_lat: float, pickup_lng: float
    ) -> Tuple[Optional[Hospital], Optional[Ambulance]]:
        # 1. Nearest hospital with available beds
        hospitals = db.query(Hospital).filter(Hospital.available_beds > 0).all()
        nearest_hospital = None
        min_hosp_dist = float("inf")
        for h in hospitals:
            dist = cls.calculate_distance_km(pickup_lat, pickup_lng, h.lat, h.lng)
            if dist < min_hosp_dist:
                min_hosp_dist = dist
                nearest_hospital = h

        # 2. Nearest available ambulance
        ambulances = db.query(Ambulance).filter(
            Ambulance.status == AmbulanceStatusEnum.AVAILABLE.value,
            Ambulance.is_active == True
        ).all()
        nearest_ambulance = None
        min_amb_dist = float("inf")
        for amb in ambulances:
            dist = cls.calculate_distance_km(pickup_lat, pickup_lng, amb.current_lat, amb.current_lng)
            if dist < min_amb_dist:
                min_amb_dist = dist
                nearest_ambulance = amb

        return nearest_hospital, nearest_ambulance

    @classmethod
    def create_and_dispatch_emergency(
        cls,
        db: Session,
        caller_name: str,
        caller_phone: str,
        pickup_lat: float,
        pickup_lng: float,
        pickup_address: str,
        chief_complaint: str,
        severity_level: str = "HIGH",
        patient_id: Optional[str] = None,
        notes: Optional[str] = None,
        user_id: Optional[str] = None
    ) -> EmergencyRequest:
        hospital, ambulance = cls.find_nearest_hospital_and_ambulance(db, pickup_lat, pickup_lng)

        emergency = EmergencyRequest(
            patient_id=patient_id,
            hospital_id=hospital.id if hospital else None,
            ambulance_id=ambulance.id if ambulance else None,
            caller_name=caller_name,
            caller_phone=caller_phone,
            pickup_lat=pickup_lat,
            pickup_lng=pickup_lng,
            pickup_address=pickup_address,
            severity_level=severity_level,
            chief_complaint=chief_complaint,
            notes=notes,
            state=EmergencyStateEnum.AMBULANCE_ASSIGNED.value if ambulance else EmergencyStateEnum.SEARCHING.value
        )
        db.add(emergency)

        if ambulance:
            ambulance.status = AmbulanceStatusEnum.DISPATCHED.value

        # Audit log
        if user_id:
            audit = AuditLog(
                user_id=user_id,
                action=AuditActionEnum.EMERGENCY_CREATED.value,
                resource_type="EMERGENCY_REQUEST",
                resource_id=emergency.id,
                details=f"Emergency dispatch created for {caller_name} at {pickup_address}"
            )
            db.add(audit)

        db.commit()
        db.refresh(emergency)
        return emergency

    @staticmethod
    def transition_state(
        db: Session,
        emergency_id: str,
        new_state: EmergencyStateEnum,
        notes: Optional[str] = None
    ) -> EmergencyRequest:
        emergency = db.query(EmergencyRequest).filter(EmergencyRequest.id == emergency_id).first()
        if not emergency:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Emergency request not found")

        emergency.state = new_state.value
        if notes:
            emergency.notes = f"{emergency.notes or ''}\n[{datetime.now(timezone.utc).isoformat()}] {notes}"

        # Update ambulance status in lockstep
        if emergency.ambulance:
            if new_state == EmergencyStateEnum.EN_ROUTE:
                emergency.ambulance.status = AmbulanceStatusEnum.DISPATCHED.value
            elif new_state == EmergencyStateEnum.ARRIVED:
                emergency.ambulance.status = AmbulanceStatusEnum.ON_SCENE.value
            elif new_state in [EmergencyStateEnum.PATIENT_PICKED_UP, EmergencyStateEnum.AT_HOSPITAL]:
                emergency.ambulance.status = AmbulanceStatusEnum.TRANSPORTING.value
            elif new_state in [EmergencyStateEnum.COMPLETED, EmergencyStateEnum.CANCELLED]:
                emergency.ambulance.status = AmbulanceStatusEnum.AVAILABLE.value

        db.commit()
        db.refresh(emergency)
        return emergency


emergency_service = EmergencyService()
