from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Vehicle
from ..schemas import VehicleCreate
from ..schemas import VehicleResponse


# Create the vehicle router
router = APIRouter(
    prefix="/vehicles",
    tags=["Vehicles"]
)


# Get all vehicles from the database
@router.get("", response_model=list[VehicleResponse])
def get_vehicles(db: Session = Depends(get_db)):

    vehicles = db.query(Vehicle).order_by(
        Vehicle.id.desc()
    ).all()

    return vehicles


# Get a vehicle using its ID
@router.get("/{vehicle_id}", response_model=VehicleResponse)
def get_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db)
):

    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id
    ).first()

    # Check if the vehicle exists
    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    return vehicle


# Add a new vehicle
@router.post(
    "",
    response_model=VehicleResponse,
    status_code=201
)
def add_vehicle(
    vehicle: VehicleCreate,
    db: Session = Depends(get_db)
):

    # Create a new vehicle using the submitted information
    new_vehicle = Vehicle(
        make=vehicle.make,
        model=vehicle.model,
        year=vehicle.year,
        registration=vehicle.registration,
        vin=vehicle.vin,
        current_mileage=vehicle.current_mileage
    )

    # Save the vehicle to the database
    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)

    return new_vehicle


# Update an existing vehicle
@router.put(
    "/{vehicle_id}",
    response_model=VehicleResponse
)
def update_vehicle(
    vehicle_id: int,
    vehicle: VehicleCreate,
    db: Session = Depends(get_db)
):

    # Find the vehicle that needs to be updated
    saved_vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id
    ).first()

    # Check if the vehicle exists
    if saved_vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    # Update the vehicle information
    saved_vehicle.make = vehicle.make
    saved_vehicle.model = vehicle.model
    saved_vehicle.year = vehicle.year
    saved_vehicle.registration = vehicle.registration
    saved_vehicle.vin = vehicle.vin
    saved_vehicle.current_mileage = vehicle.current_mileage

    # Save the changes
    db.commit()
    db.refresh(saved_vehicle)

    return saved_vehicle


# Delete an existing vehicle
@router.delete("/{vehicle_id}")
def delete_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db)
):

    # Find the vehicle that needs to be deleted
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id
    ).first()

    # Check if the vehicle exists
    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    # Delete the vehicle from the database
    db.delete(vehicle)
    db.commit()

    return {"message": "Vehicle deleted"}