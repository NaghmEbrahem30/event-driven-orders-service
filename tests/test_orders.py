from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_order_and_complete() -> None:
    create_response = client.post("/orders", json={"item": "keyboard", "quantity": 2})
    assert create_response.status_code == 200
    order_id = create_response.json()["order_id"]

    fetch_response = client.get(f"/orders/{order_id}")
    assert fetch_response.status_code == 200
    assert fetch_response.json()["status"] == "completed"


def test_get_missing_order() -> None:
    response = client.get("/orders/not-found")
    assert response.status_code == 404
