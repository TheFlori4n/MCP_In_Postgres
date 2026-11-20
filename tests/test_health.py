from fastapi.testclient import TestClient

from app.main import app


def test_create_message() -> None:
    client = TestClient(app)
    response = client.post("/api/v1/messages/", json={"content": "hello"})

    assert response.status_code == 200
    assert response.json() == {"content": "hello", "status": "received"}
