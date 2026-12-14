from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db

from ..models import (
    Vehicle,
    MaintenanceRecord,
    User
)

from ..schemas import (
    MaintenanceCreate,
    MaintenanceResponse
)

from ..auth import get_current_user


router = APIRouter(
    prefix="/records",
    tags=["Maintenance Records"]
)


# Get maintenance records belonging to the user
@router.get("", response_model=list[MaintenanceResponse])
def get_records(
    vehicle_id: int | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    query = db.query(MaintenanceRecord).join(
        Vehicle
    ).filter(
        Vehicle.owner_id == user.id
    )

    # Filter records by vehicle
    if vehicle_id is not None:

        vehicle = db.query(Vehicle).filter(
            Vehicle.id == vehicle_id,
            Vehicle.owner_id == user.id
        ).first()

        if vehicle is None:
            raise HTTPException(
                status_code=404,
                detail="Vehicle not found"
            )

        query = query.filter(
            MaintenanceRecord.vehicle_id == vehicle_id
        )

    records = query.order_by(
        MaintenanceRecord.service_date.desc(),
        MaintenanceRecord.id.desc()
    ).all()

    return records


# Get a specific maintenance record
@router.get(
    "/{record_id}",
    response_model=MaintenanceResponse
)
def get_record(
    record_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    record = db.query(MaintenanceRecord).join(
        Vehicle
    ).filter(
        MaintenanceRecord.id == record_id,
        Vehicle.owner_id == user.id
    ).first()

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
def create_record(
    data: MaintenanceCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    # Check that the vehicle belongs to the user
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == data.vehicle_id,
        Vehicle.owner_id == user.id
    ).first()

    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    record = MaintenanceRecord(
        vehicle_id=data.vehicle_id,
        service_type=data.service_type,
        service_date=data.service_date,
        mileage=data.mileage,
        cost=data.cost,
        notes=data.notes
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record


# Update a maintenance record
@router.put(
    "/{record_id}",
    response_model=MaintenanceResponse
)
def update_record(
    record_id: int,
    data: MaintenanceCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    record = db.query(MaintenanceRecord).join(
        Vehicle
    ).filter(
        MaintenanceRecord.id == record_id,
        Vehicle.owner_id == user.id
    ).first()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Maintenance record not found"
        )

    # Check ownership of the selected vehicle
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == data.vehicle_id,
        Vehicle.owner_id == user.id
    ).first()

    if vehicle is None:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    record.vehicle_id = data.vehicle_id
    record.service_type = data.service_type
    record.service_date = data.service_date
    record.mileage = data.mileage
    record.cost = data.cost
    record.notes = data.notes

    db.commit()
    db.refresh(record)

    return record


# Delete a maintenance record
@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    record = db.query(MaintenanceRecord).join(
        Vehicle
    ).filter(
        MaintenanceRecord.id == record_id,
        Vehicle.owner_id == user.id
    ).first()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Maintenance record not found"
        )

    db.delete(record)
    db.commit()

    return {
        "message": "Maintenance record deleted"
    }