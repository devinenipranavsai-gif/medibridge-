"""
Appointment Concurrency and Double-Booking Prevention Tests
"""
from datetime import datetime, timedelta, timezone
from fastapi import status


def test_appointment_booking_and_double_booking_prevention(client, test_users):
    patient_headers = {"Authorization": f"Bearer {test_users['patient_token']}"}
    doctor_id = test_users["doctor_profile"].id

    slot_time = (datetime.now(timezone.utc) + timedelta(days=2, hours=10)).replace(microsecond=0)
    slot_str = slot_time.isoformat()

    booking_payload = {
        "doctor_id": doctor_id,
        "scheduled_time": slot_str,
        "duration_minutes": 30,
        "reason": "Chest palpitation follow-up [DEMO DATA]",
        "notes": "Patient reports intermittent spikes"
    }

    # 1. First booking succeeds
    res1 = client.post("/api/v1/appointments", json=booking_payload, headers=patient_headers)
    assert res1.status_code == status.HTTP_201_CREATED
    data1 = res1.json()
    assert data1["success"] is True
    appointment_id = data1["data"]["id"]

    # 2. Concurrent/Second booking in overlapping time MUST FAIL with 409 Conflict
    res2 = client.post("/api/v1/appointments", json=booking_payload, headers=patient_headers)
    assert res2.status_code == status.HTTP_409_CONFLICT
    assert "Slot conflict" in res2.json()["message"]

    # 3. Check-In flow
    checkin_res = client.post(f"/api/v1/appointments/{appointment_id}/check-in", headers=patient_headers)
    assert checkin_res.status_code == status.HTTP_200_OK
    assert checkin_res.json()["data"]["status"] == "CHECKED_IN"


def test_appointment_cancellation_and_slot_release(client, test_users):
    patient_headers = {"Authorization": f"Bearer {test_users['patient_token']}"}
    doctor_id = test_users["doctor_profile"].id

    slot_time = (datetime.now(timezone.utc) + timedelta(days=5, hours=14)).replace(microsecond=0)
    booking_payload = {
        "doctor_id": doctor_id,
        "scheduled_time": slot_time.isoformat(),
        "duration_minutes": 30,
        "reason": "Routine Checkup [DEMO DATA]"
    }

    res = client.post("/api/v1/appointments", json=booking_payload, headers=patient_headers)
    assert res.status_code == status.HTTP_201_CREATED
    appt_id = res.json()["data"]["id"]

    # Cancel appointment
    cancel_res = client.post(
        f"/api/v1/appointments/{appt_id}/cancel",
        json={"cancellation_reason": "Schedule conflict"},
        headers=patient_headers
    )
    assert cancel_res.status_code == status.HTTP_200_OK
    assert cancel_res.json()["data"]["status"] == "CANCELLED"

    # Now the slot should be available again for re-booking
    rebook_res = client.post("/api/v1/appointments", json=booking_payload, headers=patient_headers)
    assert rebook_res.status_code == status.HTTP_201_CREATED
