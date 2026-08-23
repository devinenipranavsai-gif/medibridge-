"""
Medical Records and Consent-Gated Access Control Tests
"""
from fastapi import status


def test_doctor_record_creation_and_patient_access(client, test_users):
    doctor_headers = {"Authorization": f"Bearer {test_users['doctor_token']}"}
    patient_headers = {"Authorization": f"Bearer {test_users['patient_token']}"}
    patient_id = test_users["patient_profile"].id

    # 1. Doctor creates record
    record_payload = {
        "patient_id": patient_id,
        "record_type": "CONSULTATION",
        "title": "Cardiology Workup [DEMO DATA]",
        "description": "Patient evaluated for resting tachycardia. [DEMO DATA]",
        "diagnosis_codes": "R00.0"
    }
    create_res = client.post("/api/v1/medical-records", json=record_payload, headers=doctor_headers)
    assert create_res.status_code == status.HTTP_201_CREATED
    assert create_res.json()["data"]["diagnosis_codes"] == "R00.0"

    # 2. Patient views their own records
    patient_view_res = client.get("/api/v1/medical-records", headers=patient_headers)
    assert patient_view_res.status_code == status.HTTP_200_OK
    assert len(patient_view_res.json()["data"]) >= 1


def test_unauthorized_doctor_denied_without_consent(client, test_users):
    other_doc_headers = {"Authorization": f"Bearer {test_users['other_doc_token']}"}
    patient_id = test_users["patient_profile"].id

    # Other doctor tries to view records without consent or relationship -> 403 Forbidden
    res = client.get(f"/api/v1/medical-records?patient_id={patient_id}", headers=other_doc_headers)
    assert res.status_code == status.HTTP_403_FORBIDDEN
    assert "Access denied" in res.json()["message"]


def test_consent_grant_and_revocation_lifecycle(client, test_users):
    patient_headers = {"Authorization": f"Bearer {test_users['patient_token']}"}
    other_doc_headers = {"Authorization": f"Bearer {test_users['other_doc_token']}"}
    other_doc_user_id = test_users["other_doc_user"].id
    patient_id = test_users["patient_profile"].id

    # 1. Patient grants consent to other doctor
    grant_payload = {
        "provider_user_id": other_doc_user_id,
        "purpose": "Dermatology Second Opinion [DEMO DATA]",
        "data_scope": "ALL_RECORDS",
        "expires_in_days": 30
    }
    grant_res = client.post("/api/v1/consents", json=grant_payload, headers=patient_headers)
    assert grant_res.status_code == status.HTTP_201_CREATED
    consent_id = grant_res.json()["data"]["id"]

    # 2. Now other doctor CAN view records
    doc_view_res = client.get(f"/api/v1/medical-records?patient_id={patient_id}", headers=other_doc_headers)
    assert doc_view_res.status_code == status.HTTP_200_OK

    # 3. Patient revokes consent
    revoke_res = client.post(
        f"/api/v1/consents/{consent_id}/revoke",
        json={"revocation_reason": "Consultation concluded"},
        headers=patient_headers
    )
    assert revoke_res.status_code == status.HTTP_200_OK
    assert revoke_res.json()["data"]["status"] == "REVOKED"

    # 4. Other doctor is blocked again -> 403 Forbidden
    blocked_res = client.get(f"/api/v1/medical-records?patient_id={patient_id}", headers=other_doc_headers)
    assert blocked_res.status_code == status.HTTP_403_FORBIDDEN
