# FastAPI imports for creating API endpoints and handling dependencies
from fastapi import APIRouter, Depends, HTTPException
# SQLAlchemy session management
from sqlalchemy.orm import Session
# Local application imports
from app import crud, schemas, database

"""
Device Routes Module
-------------------
This module handles all HTTP endpoints related to device management in the IoT platform.
It provides endpoints for:
- Creating new devices
- Retrieving all devices
- Retrieving a specific device by ID

The module uses FastAPI's routing system and SQLAlchemy for database operations.
"""

# Create a router instance for device endpoints
router = APIRouter()

# Database Session Dependency
def get_db():
    """
    Dependency function to create and manage database sessions.
    
    This function:
    1. Creates a new database session
    2. Yields it to the route function
    3. Ensures the session is closed after use
    
    Returns:
        Session: SQLAlchemy database session
    """
    db = database.SessionLocal()
    try:
        yield db  # Yield the database session to the route function
    finally:
        db.close()  # Ensure the database session is closed after use

@router.post("/", response_model=schemas.Device)
def create_device(device: schemas.DeviceCreate, db: Session = Depends(get_db)):
    """
    Create a new device in the system.
    
    Args:
        device (schemas.DeviceCreate): The device data from the request body
        db (Session): Database session (automatically injected by FastAPI)
    
    Returns:
        schemas.Device: The created device data
    """
    return crud.create_device(db, device)

@router.get("/", response_model=list[schemas.Device])
def read_devices(db: Session = Depends(get_db)):
    """
    Retrieve all devices from the system.
    
    Args:
        db (Session): Database session (automatically injected by FastAPI)
    
    Returns:
        list[schemas.Device]: List of all devices
    """
    return crud.get_devices(db)

@router.get("/{device_id}", response_model=schemas.Device)
def read_device(device_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific device by its ID.
    
    Args:
        device_id (int): The ID of the device to retrieve
        db (Session): Database session (automatically injected by FastAPI)
    
    Returns:
        schemas.Device: The requested device data
    
    Raises:
        HTTPException: 404 error if device is not found
    """
    db_device = crud.get_device(db, device_id)
    if not db_device:
        raise HTTPException(status_code=404, detail="Device not found")
    return db_device