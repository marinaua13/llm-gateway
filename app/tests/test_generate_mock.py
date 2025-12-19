from fastapi.testclient import TestClient
from app.main import app


def test_generate_mock_ok():
    client = TestClient(app)

    resp = client.post(
        "/api/v1/generate",
        json={
            "client": "mock",
            "prompt": "Hello"
        }
    )
    assert resp.status_code == 200

    body = resp.json()
    assert set(body.keys()) == {"result"}
    assert body["result"]["provider"] == "mock"
    assert "Hello" in body["result"]["output"]


