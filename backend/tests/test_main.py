from fastapi.testclient import TestClient
from app.main import app, checkins, consents

client = TestClient(app)

def setup_function():
    checkins.clear()
    consents.clear()

def test_consent_required():
    response = client.post("/checkins", json={"user_id":"demo","mood":"okay","energy":3,"day":"2026-12-01"})
    assert response.status_code == 403

def test_five_day_insights_and_deletion():
    assert client.post("/consent", json={"user_id":"demo","agreed":True}).status_code == 200
    for day in range(1, 6):
        response = client.post("/checkins", json={"user_id":"demo","mood":"good","energy":4,"day":f"2026-12-{day:02d}","interests":["books"]})
        assert response.status_code == 201
    insight = client.get("/insights/demo").json()
    assert insight["ready"] is True
    assert insight["mood_counts"]["good"] == 5
    assert "books" in insight["interests"]
    assert client.delete("/users/demo/data").json()["deleted"] is True
    assert client.get("/insights/demo").status_code == 403

def test_duplicate_day_rejected():
    client.post("/consent", json={"user_id":"demo","agreed":True})
    payload = {"user_id":"demo","mood":"okay","energy":3,"day":"2026-12-01"}
    assert client.post("/checkins", json=payload).status_code == 201
    assert client.post("/checkins", json=payload).status_code == 409
