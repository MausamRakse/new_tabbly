from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_check_availability_validation():
    # Missing required fields should 422
    resp = client.post("/api/tools/check_availability", json={})
    assert resp.status_code == 422

