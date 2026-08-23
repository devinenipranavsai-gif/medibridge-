"""
Emergency Dispatch and GPS Telemetry Tests
"""
from fastapi import status


def test_emergency_dispatch_and_state_transitions(client, test_users):
    patient_headers = {"Authorization": f"Bearer {test_users['patient_token']}"}

    # 1. Create emergency
    emergency_payload = {
        "caller_name": "Witness John [DEMO DATA]",
        "caller_phone": "+1-555-9110",
        "pickup_lat": 37.7749,
        "pickup_lng": -122.4194,
        "pickup_address": "400 Market Street, Metropolis",
        "chief_complaint": "Severe acute chest pain and shortness of breath [DEMO DATA]",
        "severity_level": "CRITICAL"
    }
    res = client.post("/api/v1/emergency", json=emergency_payload, headers=patient_headers)
    assert res.status_code == status.HTTP_201_CREATED
    data = res.json()["data"]
    emergency_id = data["id"]
    assert data["severity_level"] == "CRITICAL"

    # 2. Step state machine: EN_ROUTE -> ARRIVED -> AT_HOSPITAL -> COMPLETED
    states = ["EN_ROUTE", "ARRIVED", "PATIENT_PICKED_UP", "AT_HOSPITAL", "COMPLETED"]
    for s in states:
        trans_res = client.patch(
            f"/api/v1/emergency/{emergency_id}/state",
            json={"state": s, "notes": f"Ambulance transitioned to {s}"},
            headers=patient_headers
        )
        assert trans_res.status_code == status.HTTP_200_OK
        assert trans_res.json()["data"]["state"] == s
