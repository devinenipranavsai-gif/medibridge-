"""
Doctor, Hospital, Lab, Pharmacy, and Therapy Directory Tests
"""
from fastapi import status


def test_doctor_directory_search(client, test_users):
    # List doctors
    res = client.get("/api/v1/doctors")
    assert res.status_code == status.HTTP_200_OK
    assert len(res.json()["data"]) >= 1

    # Filter by specialty
    spec_res = client.get("/api/v1/doctors?specialty=CARDIOLOGY")
    assert spec_res.status_code == status.HTTP_200_OK
    docs = spec_res.json()["data"]
    assert len(docs) >= 1
    assert docs[0]["specialty"] == "CARDIOLOGY"


def test_hospitals_directory(client, test_users):
    res = client.get("/api/v1/hospitals")
    assert res.status_code == status.HTTP_200_OK
    hosps = res.json()["data"]
    assert len(hosps) >= 1
    assert hosps[0]["available_beds"] > 0
    assert hosps[0]["bed_status_source"] == "MANUAL_FEED"
