from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_score_valid_input():
    response = client.post(
        "/score",
        json={"gpa": 2.4, "attendance_rate": 0.7, "missed_assignments": 4},
    )
    assert response.status_code == 200
    body = response.json()
    assert 0.0 <= body["risk_score"] <= 1.0
    assert isinstance(body["flag_for_review"], bool)


def test_score_rejects_invalid_gpa():
    response = client.post(
        "/score",
        json={"gpa": 5.0, "attendance_rate": 0.9, "missed_assignments": 0},
    )
    assert response.status_code == 422
