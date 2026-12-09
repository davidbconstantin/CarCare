from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Vehicle
from ..models import MaintenanceRecord
from ..schemas import MaintenanceCreate
from ..schemas import MaintenanceResponse


# Create the maintenance router
router = APIRouter(
    prefix="/records",
    tags=["Maintenance Records"]
)


# Get maintenance records from the database
@router.get("", response_model=list[MaintenanceResponse])
def get_records(
    vehicle_id: int | None = None,
    db: Session = Depends(get_db)
):

    # Check if a vehicle has been selected
    if vehicle_id is not None:

        vehicle = db.query(Vehicle).filter(
            Vehicle.id == vehicle_id
        ).first()

        if vehicle is None:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        # Get records for the selected vehicle
        records = db.query(MaintenanceRecord).filter(
            MaintenanceRecord.vehicle_id == vehicle_id
        ).order_by(
            MaintenanceRecord.service_date.desc(),
            MaintenanceRecord.id.desc()
        ).all()

    else:

        # Get records for all vehicles
        records = db.query(MaintenanceRecord).order_by(
            MaintenanceRecord.service_date.desc(),
            MaintenanceRecord.id.desc()
        ).all()

    return records


# Get a maintenance record using its ID
@router.get(
    "/{record_id}",
    response_model=MaintenanceResponse
)
def get_record(
    record_id: int,
    db: Session = Depends(get_db)
):

    record = db.query(MaintenanceRecord).filter(
        MaintenanceRecord.id == record_id
    ).first()

    # Check if the record exists
    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Maintenance record not found"
        )

    return record


# Add a new maintenance record
@router.post(
    "",
    response_model=MaintenanceResponse,
    status_code=201
)
def add_record(
    record: MaintenanceCreate,
    db: Session = Depends(get_db)
):

    # Find the vehicle connected to the record
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == record.vehicle_id
    ).first()

    # Check if the vehicle exists
    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    # Create the maintenance record
    new_record = MaintenanceRecord(
        vehicle_id=record.vehicle_id,
        service_type=record.service_type,
        service_date=record.service_date,
        mileage=record.mileage,
        cost=record.cost,
        notes=record.notes
    )

    # Save the record
    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return new_record


# Update an existing maintenance record
@router.put(
    "/{record_id}",
    response_model=MaintenanceResponse
)
def update_record(
    record_id: int,
    record: MaintenanceCreate,
    db: Session = Depends(get_db)
):

    # Find the maintenance record
    saved_record = db.query(MaintenanceRecord).filter(
        MaintenanceRecord.id == record_id
    ).first()

    # Check if the record exists
    if saved_record is None:
        raise HTTPException(
            status_code=404,
            detail="Maintenance record not found"
        )

    # Find the vehicle connected to the updated record
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == record.vehicle_id
    ).first()

    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    # Update the maintenance information
    saved_record.vehicle_id = record.vehicle_id
    saved_record.service_type = record.service_type
    saved_record.service_date = record.service_date
    saved_record.mileage = record.mileage
    saved_record.cost = record.cost
    saved_record.notes = record.notes

    # Save the changes
    db.commit()
    db.refresh(saved_record)

    return saved_record


# Delete a maintenance record
@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db)
):

    # Find the maintenance record
    record = db.query(MaintenanceRecord).filter(
        MaintenanceRecord.id == record_id
    ).first()

    # Check if the record exists
    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Maintenance record not found"
        )

    # Delete the record
    db.delete(record)
    db.commit()

    return {"message": "Maintenance record deleted"}