from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_and_health():
    assert client.get("/").status_code == 200
    assert client.get("/health").status_code == 200


def test_predict_and_list():
    res = client.post("/predict", json={"title": "Submit ML assignment", "hours_left": 12})
    assert res.status_code == 200
    body = res.json()
    assert body["priority"] == "high"

    tasks_res = client.get("/tasks")
    assert tasks_res.status_code == 200
    assert tasks_res.json()["count"] >= 1
