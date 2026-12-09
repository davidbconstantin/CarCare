from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Date
from sqlalchemy import ForeignKey
from sqlalchemy import CheckConstraint
from sqlalchemy.orm import relationship

from .database import Base


# Vehicle table
class Vehicle(Base):
    __tablename__ = "vehicles"

    # Vehicle information
    id = Column(Integer, primary_key=True, index=True)
    make = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)
    registration = Column(String(30), nullable=False)
    vin = Column(String(17), nullable=False, default="")
    current_mileage = Column(Integer, nullable=False)

    # A vehicle can have multiple maintenance records
    records = relationship(
        "MaintenanceRecord",
        back_populates="vehicle",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    # Database validation
    __table_args__ = (
        CheckConstraint("year >= 1900 AND year <= 2100"),
        CheckConstraint("current_mileage >= 0"),
    )


# Maintenance records table
class MaintenanceRecord(Base):
    __tablename__ = "maintenance_records"

    id = Column(Integer, primary_key=True, index=True)

    # ID of the vehicle that owns the record
    vehicle_id = Column(
        Integer,
        ForeignKey("vehicles.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Maintenance information
    service_type = Column(String(100), nullable=False)
    service_date = Column(Date, nullable=False)
    mileage = Column(Integer, nullable=False)
    cost = Column(Float, nullable=False)
    notes = Column(String(1000), nullable=False, default="")

    # Connect the maintenance record to a vehicle
    vehicle = relationship(
        "Vehicle",
        back_populates="records"
    )

    # Database validation
    __table_args__ = (
        CheckConstraint("mileage >= 0"),
        CheckConstraint("cost >= 0"),
    )