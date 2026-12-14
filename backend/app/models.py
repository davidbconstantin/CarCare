from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    ForeignKey,
    CheckConstraint
)

from sqlalchemy.orm import relationship
from .database import Base


# Stores registered user accounts
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(
        String(254),
        unique=True,
        nullable=False,
        index=True
    )

    password_hash = Column(String(255), nullable=False)

    vehicles = relationship(
        "Vehicle",
        back_populates="owner",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


# Stores vehicle information
class Vehicle(Base):

    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)

    make = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)

    registration = Column(String(30), nullable=False)
    vin = Column(String(17), nullable=False, default="")

    current_mileage = Column(Integer, nullable=False)

    # Each vehicle belongs to a registered user
    owner_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    owner = relationship(
        "User",
        back_populates="vehicles"
    )

    records = relationship(
        "MaintenanceRecord",
        back_populates="vehicle",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    __table_args__ = (
        CheckConstraint(
            "year >= 1900 AND year <= 2100"
        ),
        CheckConstraint("current_mileage >= 0"),
    )


# Stores maintenance information for each vehicle
class MaintenanceRecord(Base):

    __tablename__ = "maintenance_records"

    id = Column(Integer, primary_key=True, index=True)

    vehicle_id = Column(
        Integer,
        ForeignKey("vehicles.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    service_type = Column(String(100), nullable=False)
    service_date = Column(Date, nullable=False)
    mileage = Column(Integer, nullable=False)
    cost = Column(Float, nullable=False)

    notes = Column(
        String(1000),
        nullable=False,
        default=""
    )

    vehicle = relationship(
        "Vehicle",
        back_populates="records"
    )

    __table_args__ = (
        CheckConstraint("mileage >= 0"),
        CheckConstraint("cost >= 0"),
    )