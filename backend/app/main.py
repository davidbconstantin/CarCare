import sqlite3
from pathlib import Path
from contextlib import closing
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ConfigDict

# Create the FastAPI application
app = FastAPI(title="CarCare API")

# Allow the frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["*"]
)

# Location of the local database
DB = Path(__file__).resolve().parent.parent / "carcare.db"


# Vehicle model with basic input validation
class Vehicle(BaseModel):
    # Remove unnecessary spaces from text inputs
    model_config = ConfigDict(str_strip_whitespace=True)

    make: str = Field(min_length=1, max_length=100)
    model: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1900, le=2100)
    current_mileage: int = Field(ge=0)


# Connect to the SQLite database
def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row

    # Create the vehicles table if it does not exist
    db.execute(
        "CREATE TABLE IF NOT EXISTS vehicles (id INTEGER PRIMARY KEY, make TEXT NOT NULL, model TEXT NOT NULL, year INTEGER NOT NULL, current_mileage INTEGER NOT NULL)"
    )

    return db


# Main endpoint to check if the API is working
@app.get("/")
def home():
    return {"message": "Welcome to CarCare"}


# Get all saved vehicles from the database
@app.get("/vehicles")
def vehicles():
    with closing(connect()) as db:
        return [
            dict(row) for row in db.execute(
                "SELECT * FROM vehicles ORDER BY id DESC"
            )
        ]


# Add a new vehicle to the database
@app.post("/vehicles", status_code=201)
def add_vehicle(vehicle: Vehicle):
    with closing(connect()) as db:

        # Insert vehicle details using query parameters
        cursor = db.execute(
            "INSERT INTO vehicles (make, model, year, current_mileage) VALUES (?, ?, ?, ?)",
            (
                vehicle.make,
                vehicle.model,
                vehicle.year,
                vehicle.current_mileage
            )
        )

        # Save changes to the database
        db.commit()

        # Return the newly added vehicle
        return {"id": cursor.lastrowid, **vehicle.model_dump()}


# Delete a vehicle using its ID
@app.delete("/vehicles/{vehicle_id}")
def delete_vehicle(vehicle_id: int):
    with closing(connect()) as db:
        cursor = db.execute(
            "DELETE FROM vehicles WHERE id = ?",
            (vehicle_id,)
        )

        # Return an error if the vehicle does not exist
        if cursor.rowcount == 0:
            raise HTTPException(404, "Vehicle not found")

        db.commit()

        return {"message": "Vehicle deleted"}