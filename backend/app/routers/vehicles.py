from ..models import MaintenanceRecord

from ..maintenance import (
    calculate_total_cost,
    generate_alerts,
    count_overdue
)

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Vehicle, User
from ..schemas import VehicleCreate, VehicleResponse
from ..auth import get_current_user


router = APIRouter(
    prefix="/vehicles",
    tags=["Vehicles"]
)


# Get all vehicles belonging to the current user
@router.get("", response_model=list[VehicleResponse])
def get_vehicles(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    vehicles = db.query(Vehicle).filter(
        Vehicle.owner_id == user.id
    ).order_by(Vehicle.id.desc()).all()

    return vehicles


# Get a specific vehicle
@router.get("/{vehicle_id}", response_model=VehicleResponse)
def get_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id,
        Vehicle.owner_id == user.id
    ).first()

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
def create_vehicle(
    data: VehicleCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    vehicle = Vehicle(
        make=data.make,
        model=data.model,
        year=data.year,
        registration=data.registration,
        vin=data.vin,
        current_mileage=data.current_mileage,
        owner_id=user.id
    )

    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)

    return vehicle


# Update an existing vehicle
@router.put("/{vehicle_id}", response_model=VehicleResponse)
def update_vehicle(
    vehicle_id: int,
    data: VehicleCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id,
        Vehicle.owner_id == user.id
    ).first()

    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    vehicle.make = data.make
    vehicle.model = data.model
    vehicle.year = data.year
    vehicle.registration = data.registration
    vehicle.vin = data.vin
    vehicle.current_mileage = data.current_mileage

    db.commit()
    db.refresh(vehicle)

    return vehicle


# Delete a vehicle
@router.delete("/{vehicle_id}")
def delete_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id,
        Vehicle.owner_id == user.id
    ).first()

    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    db.delete(vehicle)
    db.commit()

    return {
        "message": "Vehicle deleted"
    }

# Get maintenance information for a vehicle
@router.get("/{vehicle_id}/insights")
def get_vehicle_insights(
    vehicle_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    # Check that the vehicle belongs to the user
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id,
        Vehicle.owner_id == user.id
    ).first()

    if vehicle is None:

        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    # Get maintenance records for the vehicle
    records = db.query(MaintenanceRecord).filter(
        MaintenanceRecord.vehicle_id == vehicle_id
    ).all()

    # Calculate maintenance information
    total_cost = calculate_total_cost(records)

    alerts = generate_alerts(
        records,
        vehicle.current_mileage
    )

    overdue = count_overdue(alerts)

    return {
        "vehicle_id": vehicle.id,
        "vehicle": f"{vehicle.make} {vehicle.model}",
        "current_mileage": vehicle.current_mileage,
        "total_records": len(records),
        "total_cost": total_cost,
        "overdue_services": overdue,
        "maintenance_alerts": alerts
    }