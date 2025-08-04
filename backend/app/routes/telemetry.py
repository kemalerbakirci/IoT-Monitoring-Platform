"""
Telemetry Routes Module
----------------------
This module handles all HTTP endpoints related to device telemetry (sensor data) in the IoT platform.

Key Concepts for Beginners:
--------------------------
1. API Routes: These are like addresses where the client (frontend/apps) can send requests
2. HTTP Methods:
   - POST: Used to create new data (like saving a new sensor reading)
   - GET: Used to retrieve data (like getting sensor history)
3. Path Parameters: Variables in the URL (like {device_id})
4. Dependencies: Functions that run before the main function (like getting a database connection)
5. Error Handling: Using try/except and HTTP exceptions to handle problems
"""

# Import required modules
from fastapi import APIRouter, Depends, HTTPException  # FastAPI web framework components
from sqlalchemy.orm import Session  # Database session management
from typing import List  # For type hinting lists
from app import crud, schemas, database  # Our local modules

# Create a router object - this helps organize our API endpoints
router = APIRouter()

# Database Session Dependency
def get_db():
    """
    Creates and manages database connections for each request.
    
    This is a dependency that:
    1. Creates a new database connection when a request comes in
    2. Passes that connection to our route function
    3. Closes the connection when the request is done
    4. Uses 'yield' to keep the connection alive during the request
    
    FastAPI will automatically handle this for each request!
    """
    # Create a new database session
    db = database.SessionLocal()
    try:
        # Give the database session to the route function
        yield db
    finally:
        # Make sure we always close the session, even if there's an error
        db.close()

@router.post("/{device_id}/telemetry", response_model=schemas.TelemetryResponse)
def create_telemetry(
    device_id: int,  # This comes from the URL
    telemetry: schemas.TelemetryBase,  # This comes from the request body (JSON)
    db: Session = Depends(get_db)  # This comes from our dependency above
):
    """
    Store a new telemetry (sensor reading) for a specific device.
    
    URL Example: POST http://localhost:8000/devices/1/telemetry
    Request Body Example:
    {
        "value": 25.5  # e.g., temperature reading
    }
    
    The function will:
    1. Check if the device exists
    2. Create a new telemetry record for that device
    3. Return the created record with timestamp
    
    Args:
        device_id (int): The ID of the device (from URL)
        telemetry (schemas.TelemetryBase): The sensor data (from request body)
        db (Session): Database connection (automatically provided by FastAPI)
        
    Returns:
        schemas.TelemetryResponse: The created telemetry record including:
        - id: The unique ID of this reading
        - device_id: Which device it belongs to
        - value: The sensor reading value
        - timestamp: When it was recorded
        
    Raises:
        HTTPException: 404 error if the device doesn't exist
    """
    # First, check if the device exists in our database
    device = crud.get_device(db, device_id)
    if not device:
        # If device not found, tell the client with a 404 error
        raise HTTPException(
            status_code=404,
            detail=f"Device with id {device_id} not found"
        )
    
    # If device exists, create and save the telemetry record
    return crud.create_telemetry(db, telemetry, device_id)

@router.get("/{device_id}/telemetry", response_model=List[schemas.TelemetryResponse])
def get_device_telemetry(
    device_id: int,  # From URL
    limit: int = 10,  # Query parameter, like ?limit=20
    db: Session = Depends(get_db)  # Database dependency
):
    """
    Get the history of telemetry readings for a specific device.
    
    URL Example: GET http://localhost:8000/devices/1/telemetry?limit=5
    
    The function will:
    1. Check if the device exists
    2. Get the most recent telemetry readings
    3. Return them in order, newest first
    
    Args:
        device_id (int): Which device to get readings for
        limit (int): How many readings to return (default: 10)
        db (Session): Database connection
        
    Returns:
        List[schemas.TelemetryResponse]: A list of telemetry readings, each containing:
        - id: Reading ID
        - device_id: Which device it's from
        - value: The sensor value
        - timestamp: When it was recorded
        
    Raises:
        HTTPException: 404 error if the device doesn't exist
    """
    # First, verify the device exists
    device = crud.get_device(db, device_id)
    if not device:
        raise HTTPException(
            status_code=404,
            detail=f"Device with id {device_id} not found"
        )
    
    # Get and return the telemetry history
    return crud.get_telemetry_by_device(db, device_id, limit)
