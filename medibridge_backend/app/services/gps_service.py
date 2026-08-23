"""
GPS Telemetry and Simulation Service
Designed to receive real GPS/IoT hardware streams (ESP32 / 4G modules) or simulate smooth movement.
"""
from datetime import datetime, timezone
import math
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models.emergency import Ambulance, GPSTelemetryLog


class GPSService:
    @staticmethod
    def record_telemetry(
        db: Session,
        ambulance_id: str,
        lat: float,
        lng: float,
        speed: float,
        heading: float,
        accuracy: float = 5.0
    ) -> Ambulance:
        """Records telemetry ping into log and updates current ambulance position."""
        ambulance = db.query(Ambulance).filter(Ambulance.id == ambulance_id).first()
        if not ambulance:
            return None

        ambulance.current_lat = lat
        ambulance.current_lng = lng
        ambulance.speed = speed
        ambulance.heading = heading
        ambulance.accuracy = accuracy
        ambulance.last_ping_at = datetime.now(timezone.utc)

        log = GPSTelemetryLog(
            ambulance_id=ambulance_id,
            lat=lat,
            lng=lng,
            speed=speed,
            heading=heading,
            accuracy=accuracy,
            timestamp=datetime.now(timezone.utc)
        )
        db.add(log)
        db.commit()
        db.refresh(ambulance)
        return ambulance

    @staticmethod
    def simulate_next_step(
        current_lat: float, current_lng: float,
        target_lat: float, target_lng: float,
        step_ratio: float = 0.15
    ) -> Dict[str, float]:
        """Calculates intermediate GPS coordinate step towards destination."""
        next_lat = current_lat + (target_lat - current_lat) * step_ratio
        next_lng = current_lng + (target_lng - current_lng) * step_ratio

        # Calculate bearing angle
        y = math.sin(math.radians(target_lng - current_lng)) * math.cos(math.radians(target_lat))
        x = (
            math.cos(math.radians(current_lat)) * math.sin(math.radians(target_lat))
            - math.sin(math.radians(current_lat)) * math.cos(math.radians(target_lat)) * math.cos(math.radians(target_lng - current_lng))
        )
        bearing = (math.degrees(math.atan2(y, x)) + 360) % 360

        return {
            "lat": round(next_lat, 6),
            "lng": round(next_lng, 6),
            "speed": 55.0,  # km/h
            "heading": round(bearing, 1),
            "accuracy": 4.2
        }


gps_service = GPSService()
