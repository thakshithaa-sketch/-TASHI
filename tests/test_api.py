from unittest.mock import Mock


from fastapi import Query
from fastapi.testclient import TestClient

from app.main import app
from app.db.session import get_db
client = TestClient(app)

error_client = TestClient(app, raise_server_exceptions=False)

# Temporary endpoint for testing validation
@app.get("/test-validation")
def validation_endpoint(age: int = Query(...)):
    return {"age": age}


def test_validation_error():
    response = client.get("/test-validation?age=abc")

    assert response.status_code == 422

    data = response.json()

    assert data["error"]["code"] == 422
    assert data["error"]["message"] == "Invalid request data."


def test_health_endpoint():
    response = client.get("/api/health")

    assert response.status_code == 200

    data = response.json()

    assert data["app"] == "TASHI"
    assert data["status"] == "running"
    assert data["version"] == "0.1.0"
    assert data["environment"] == "development"


def test_dashboard_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]

@app.get("/test-server-error")
def server_error_endpoint():
    raise RuntimeError("Simulated internal failure")

def test_not_found_error():
    response = client.get("/nonexistent")

    assert response.status_code == 404

    data = response.json()

    assert data["error"]["code"] == 404
    assert data["error"]["message"] == "Not Found"



def test_internal_server_error():
    response = error_client.get("/test-server-error")

    assert response.status_code == 500

    data = response.json()

    assert data["error"]["code"] == 500
    assert data["error"]["message"] == "An unexpected error occurred."

def test_database_health_endpoint():
    fake_db = Mock()

    app.dependency_overrides[get_db] = lambda: fake_db

    try:
        response = client.get("/api/db-health")
    finally:
        app.dependency_overrides.pop(get_db, None)

    assert response.status_code == 200

    data = response.json()

    assert data["database"] == "tashi_db"
    assert data["status"] == "connected"
    assert fake_db.execute.called