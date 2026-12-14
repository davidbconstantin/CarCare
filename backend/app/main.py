from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base
from .database import engine
from .routers import vehicles
from .routers import records
from .routers import users


# Create the database tables when the API starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


# Create the FastAPI application
app = FastAPI(
    title="CarCare API",
    version="0.3.0",
    lifespan=lifespan
)


# Allow the frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"]
)


# Add the vehicle and maintenance routes
app.include_router(vehicles.router)
app.include_router(records.router)
app.include_router(users.router)

# Main endpoint
@app.get("/")
def home():
    return {"message": "Welcome to CarCare"}


# Check if the API is running
@app.get("/health")
def health():
    return {"status": "ok"}