from fastapi.testclient import TestClient
from app.main import app


def test_generate_unknown_client_returns_400():
    client = TestClient(app)
    resp = client.post(
        "/api/v1/generate",
        json={
            "client": "unknown",
            "prompt": "Hello"
        }
    )
    assert resp.status_code == 400

    body = resp.json()
    assert "error" in body
    assert "available" in body
    assert isinstance(body["available"], list)
    assert "mock" in body["available"]
