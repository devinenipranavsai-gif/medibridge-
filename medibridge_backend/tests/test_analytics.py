"""
Pandas Analytics and AI Clinical Triage Tests
"""
from fastapi import status


def test_ai_triage_emergency_detection(client):
    # Emergency symptom test
    em_res = client.post("/api/v1/ai/chat", json={
        "message": "My father is having sudden crushing chest pain and shortness of breath!"
    })
    assert em_res.status_code == status.HTTP_200_OK
    data = em_res.json()["data"]
    assert data["emergency_flag"] is True
    assert "CRITICAL WARNING" in data["guidance"]
    assert "Disclaimer" in data["disclaimer"]


def test_ai_triage_clinical_routing(client):
    # Routine dermatology symptom test
    skin_res = client.post("/api/v1/ai/chat", json={
        "message": "I noticed an itchy red rash and eczema patch on my left arm for the last 3 days."
    })
    assert skin_res.status_code == status.HTTP_200_OK
    data = skin_res.json()["data"]
    assert data["emergency_flag"] is False
    assert data["suggested_specialty"] == "DERMATOLOGY"
    assert "Disclaimer" in data["disclaimer"]


def test_analytics_endpoints(client, test_users):
    admin_headers = {"Authorization": f"Bearer {test_users['admin_token']}"}

    # Appointments Analytics
    app_res = client.get("/api/v1/analytics/appointments", headers=admin_headers)
    assert app_res.status_code == status.HTTP_200_OK
    assert "completion_rate_pct" in app_res.json()["data"]

    # Doctors Analytics
    doc_res = client.get("/api/v1/analytics/doctors", headers=admin_headers)
    assert doc_res.status_code == status.HTTP_200_OK
    assert "total_active_doctors" in doc_res.json()["data"]

    # Emergency Analytics
    em_res = client.get("/api/v1/analytics/emergency", headers=admin_headers)
    assert em_res.status_code == status.HTTP_200_OK
    assert "bed_occupancy_rate_pct" in em_res.json()["data"]
