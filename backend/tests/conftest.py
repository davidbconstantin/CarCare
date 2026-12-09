import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy import event
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base
from app.database import get_db


# Create a separate database for testing
@pytest.fixture
def client(tmp_path):

    database_path = tmp_path / "test_carcare.db"

    engine = create_engine(
        f"sqlite:///{database_path}",
        connect_args={"check_same_thread": False}
    )

    # Enable foreign keys in the testing database
    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, record):
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    TestingSession = sessionmaker(bind=engine)

    # Create the testing tables
    Base.metadata.create_all(bind=engine)

    # Use the testing database instead of the main database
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
        # Clean up after each test
        test_client.close()
        app.dependency_overrides.clear()
        engine.dispose()