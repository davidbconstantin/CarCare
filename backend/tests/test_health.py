from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# Check if the API is running
def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}