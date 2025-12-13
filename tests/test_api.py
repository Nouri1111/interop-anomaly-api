import pytest
from fastapi.testclient import TestClient
from app.main import app
from uuid import UUID

client = TestClient(app)


# Helper for anomaly creation
def create_anomaly():
    data = {"oc_id": "OC123", "address_id": "ADDR123", "description": "valid description"}
    resp = client.post("/anomalies", json=data)
    return resp

def test_create_anomaly_returns_acknowledged():
    resp = create_anomaly()
    assert resp.status_code == 201
    body = resp.json()
    assert body["status"] == "ACKNOWLEDGED"
    assert UUID(body["id"])
    assert body["oc_id"] == "OC123"
    assert body["address_id"] == "ADDR123"
    assert body["description"] == "valid description"
    assert "created_at" in body

def test_get_anomaly_by_id():
    create_resp = create_anomaly()
    assert create_resp.status_code == 201
    anomaly_id = create_resp.json()["id"]
    get_resp = client.get(f"/anomalies/{anomaly_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == anomaly_id

def test_cancel_anomaly_happy_path():
    create_resp = create_anomaly()
    assert create_resp.status_code == 201
    anomaly_id = create_resp.json()["id"]
    cancel_resp = client.post(f"/anomalies/{anomaly_id}/cancel")
    assert cancel_resp.status_code == 200
    assert cancel_resp.json()["status"] == "CANCELED"

def test_cancel_anomaly_invalid_transition_returns_409():
    create_resp = create_anomaly()
    assert create_resp.status_code == 201
    anomaly_id = create_resp.json()["id"]
    first_cancel = client.post(f"/anomalies/{anomaly_id}/cancel")
    assert first_cancel.status_code == 200
    resp = client.post(f"/anomalies/{anomaly_id}/cancel")  # second cancel
    assert resp.status_code == 409
    assert "Cannot cancel anomaly" in resp.json()["message"]

def test_validation_missing_required_field_returns_422():
    resp = client.post("/anomalies", json={"oc_id": "OC123", "description": "valid description"})
    assert resp.status_code == 422
