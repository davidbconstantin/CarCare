from datetime import date
from pydantic import BaseModel
from pydantic import Field
from pydantic import ConfigDict
from pydantic import BaseModel, Field, ConfigDict, EmailStr

# Validate vehicle information entered by the user
class VehicleCreate(BaseModel):

    # Remove unnecessary spaces
    model_config = ConfigDict(str_strip_whitespace=True)

    make: str = Field(min_length=1, max_length=100)
    model: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1900, le=2100)
    registration: str = Field(min_length=1, max_length=30)
    vin: str = Field(default="", max_length=17)
    current_mileage: int = Field(ge=0)


# Return vehicle information from the database
class VehicleResponse(VehicleCreate):

    model_config = ConfigDict(from_attributes=True)

    id: int


# Validate maintenance information
class MaintenanceCreate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    vehicle_id: int = Field(gt=0)
    service_type: str = Field(min_length=1, max_length=100)
    service_date: date
    mileage: int = Field(ge=0)
    cost: float = Field(ge=0, allow_inf_nan=False)
    notes: str = Field(default="", max_length=1000)


# Return maintenance information from the database
class MaintenanceResponse(MaintenanceCreate):

    model_config = ConfigDict(from_attributes=True)

    id: int

    # Information required to register an account
class UserCreate(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=12,
        max_length=128
    )


# Information required to log in
class UserLogin(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=1,
        max_length=128
    )


# User information returned by the API
class UserResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr


# Authentication token returned after login
class TokenResponse(BaseModel):

    access_token: str
    token_type: str