"""
Authentication and Role-Based Access Control Tests
"""
from fastapi import status


def test_register_and_login_flow(client):
    # 1. Register new patient
    register_payload = {
        "email": "newpatient@test.com",
        "password": "SecurePassword123!",
        "full_name": "New Patient [DEMO DATA]",
        "role": "PATIENT",
        "phone": "+1-555-9090"
    }
    reg_res = client.post("/api/v1/auth/register", json=register_payload)
    assert reg_res.status_code == status.HTTP_201_CREATED
    data = reg_res.json()
    assert data["success"] is True
    assert data["data"]["email"] == "newpatient@test.com"

    # 2. Login
    login_res = client.post("/api/v1/auth/login", json={
        "email": "newpatient@test.com",
        "password": "SecurePassword123!"
    })
    assert login_res.status_code == status.HTTP_200_OK
    login_data = login_res.json()
    assert "access_token" in login_data["data"]
    token = login_data["data"]["access_token"]

    # 3. Access Protected /me
    me_res = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me_res.status_code == status.HTTP_200_OK
    assert me_res.json()["data"]["email"] == "newpatient@test.com"


def test_invalid_login_rejection(client):
    res = client.post("/api/v1/auth/login", json={
        "email": "nonexistent@test.com",
        "password": "WrongPassword!"
    })
    assert res.status_code == status.HTTP_401_UNAUTHORIZED
    assert res.json()["success"] is False


def test_rbac_unauthorized_rejection(client, test_users):
    # Patient attempting to access Admin-only Audit endpoint
    headers = {"Authorization": f"Bearer {test_users['patient_token']}"}
    res = client.get("/api/v1/audit/logs", headers=headers)
    assert res.status_code == status.HTTP_403_FORBIDDEN
    assert res.json()["success"] is False
