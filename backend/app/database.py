import os
from dotenv import load_dotenv
from pathlib import Path
from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker


# Load environment variables
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# Location of the SQLite database
DB = Path(__file__).resolve().parent.parent / "carcare_v03.db"

# Get the database URL from the environment
DATABASE_URL = os.getenv("DATABASE_URL")

# Use SQLite if no database URL is provided
if not DATABASE_URL:
    DATABASE_URL = f"sqlite:///{DB}"


# Support PostgreSQL connection URLs from Render
if DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgresql://",
        "postgresql+psycopg://",
        1
    )

elif DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://",
        "postgresql+psycopg://",
        1
    )


# Set up the database connection
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True
    )


# Enable foreign keys for SQLite
def enable_foreign_keys(connection, record):
    cursor = connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


if DATABASE_URL.startswith("sqlite"):
    event.listen(engine, "connect", enable_foreign_keys)


# Create the database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base class for the database models
Base = declarative_base()


# Get a database session
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()