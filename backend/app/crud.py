# Import required SQLAlchemy session for database operations
from sqlalchemy.orm import Session
# Import our models (database tables) and schemas (Pydantic models for data validation)
from app import models, schemas

"""
CRUD Operations Explanation for Beginners:
----------------------------------------
CRUD stands for Create, Read, Update, Delete - these are the basic operations we perform on databases.
This file contains functions that handle these operations for our IoT devices and their data.

Each function typically:
1. Takes a database session (db) as parameter to interact with the database
2. May take additional parameters for the data we want to work with
3. Returns the result of the database operation

Common SQLAlchemy Operations Used:
- db.add(): Add a new record to the database
- db.commit(): Save changes to the database
- db.refresh(): Refresh the object with data from the database
- db.query(): Start building a database query
- .filter(): Add conditions to a query
- .all(): Get all results
- .first(): Get the first result
"""

# ============ DEVICE CRUD OPERATIONS ============

def create_device(db: Session, device: schemas.DeviceCreate):
    """
    Create a new device in the database.
    
    Args:
        db (Session): Database session for performing database operations
        device (schemas.DeviceCreate): Pydantic model containing the device data (name and type)
    
    Returns:
        models.Device: The newly created device object
    """
    # Create a new Device object with the provided name and type
    db_device = models.Device(name=device.name, type=device.type)
    # Add the new device to the database session
    db.add(db_device)
    # Commit the transaction to save changes to the database
    db.commit()
    # Refresh the device object to ensure it has all current data
    db.refresh(db_device)
    # Return the newly created device
    return db_device

def get_devices(db: Session):
    """
    Get all devices from the database.
    
    Args:
        db (Session): Database session
        
    Returns:
        List[models.Device]: List of all devices
    """
    return db.query(models.Device).all()

def get_device(db: Session, device_id: int):
    """
    Get a specific device by ID.
    
    Args:
        db (Session): Database session
        device_id (int): ID of the device to retrieve
        
    Returns:
        models.Device: Device object if found, None otherwise
    """
    return db.query(models.Device).filter(models.Device.id == device_id).first()

# ============ TELEMETRY CRUD OPERATIONS ============

def create_telemetry(db: Session, telemetry: schemas.TelemetryCreate, device_id: int):
    """
    Create a new telemetry record for a device.
    
    Args:
        db (Session): Database session
        telemetry (schemas.TelemetryCreate): Telemetry data to create
        device_id (int): ID of the device this telemetry belongs to
        
    Returns:
        models.Telemetry: Created telemetry object
    """
    db_telemetry = models.Telemetry(
        device_id=device_id,
        value=telemetry.value
    )
    db.add(db_telemetry)
    db.commit()
    db.refresh(db_telemetry)
    return db_telemetry

def get_telemetry_by_device(db: Session, device_id: int, limit: int = 10):
    """
    Get the latest telemetry records for a specific device.
    
    Args:
        db (Session): Database session
        device_id (int): ID of the device to get telemetry for
        limit (int, optional): Maximum number of records to return. Defaults to 10.
        
    Returns:
        List[models.Telemetry]: List of telemetry records ordered by timestamp descending
    """
    return db.query(models.Telemetry)\
        .filter(models.Telemetry.device_id == device_id)\
        .order_by(models.Telemetry.timestamp.desc())\
        .limit(limit)\
        .all()

def get_devices(db: Session):
    """
    Retrieve all devices from the database.
    
    Args:
        db (Session): Database session for performing database operations
    
    Returns:
        List[models.Device]: List of all devices in the database
    """
    # Query the Device table and return all records
    return db.query(models.Device).all()

def get_device(db: Session, device_id: int):
    """
    Retrieve a specific device by its ID.
    
    Args:
        db (Session): Database session for performing database operations
        device_id (int): The ID of the device to retrieve
    
    Returns:
        models.Device: The device with the specified ID, or None if not found
    """
    # Query the Device table, filter by ID, and return the first match
    return db.query(models.Device).filter(models.Device.id == device_id).first()