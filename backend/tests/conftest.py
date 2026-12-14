import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

# Secret key used only for automated testing
os.environ["SECRET_KEY"] = "carcare-automated-testing-key-not-for-production"

from app.main import app
from app.database import Base, get_db


# Create a separate database for testing
@pytest.fixture
def anonymous_client(tmp_path):

    database = tmp_path / "test.db"

    engine = create_engine(
        f"sqlite:///{database}",
        connect_args={"check_same_thread": False}
    )

    # Enable foreign key relationships
    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, record):

        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    TestingSession = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )

    Base.metadata.create_all(bind=engine)

    def override_get_db():

        db = TestingSession()

        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    test_client = TestClient(app)

    try:
        yield test_client

    finally:
        test_client.close()
        app.dependency_overrides.clear()
        engine.dispose()


# Create an authenticated client for protected endpoints
@pytest.fixture
def client(anonymous_client):

    account = {
        "email": "testing@example.com",
        "password": "TestingPassword2026!"
    }

    response = anonymous_client.post(
        "/auth/register",
        json=account
    )

    assert response.status_code == 201

    response = anonymous_client.post(
        "/auth/login",
        json=account
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    anonymous_client.headers.update({
        "Authorization": f"Bearer {token}"
    })

    return anonymous_client