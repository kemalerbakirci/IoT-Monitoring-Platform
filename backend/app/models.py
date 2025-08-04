# Import necessary SQLAlchemy components for database modeling
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey  # Various column types
from sqlalchemy.orm import relationship  # For defining relationships between tables
from datetime import datetime  # For handling timestamp fields
from app.database import Base  # Base class for declarative models

class Device(Base):
    """
    Device model representing IoT devices in the system.
    This table stores basic information about each device including its name and type.
    """
    __tablename__ = "devices"  # Name of the table in the database

    # Primary key for uniquely identifying each device
    id = Column(Integer, primary_key=True, index=True)  # Auto-incrementing ID
    
    # Device properties
    name = Column(String, nullable=False)  # Device name, required field
    type = Column(String, nullable=False)  # Device type (e.g., sensor, actuator), required field
    created_at = Column(DateTime, default=datetime.utcnow)  # Timestamp when device was added

    # Relationship with Telemetry table (one-to-many)
    # One device can have multiple telemetry records
    telemetry = relationship("Telemetry", back_populates="device")


class Telemetry(Base):
    """
    Telemetry model for storing device measurements and readings.
    Each record represents a single measurement from a specific device at a specific time.
    """
    __tablename__ = "telemetry"  # Name of the table in the database

    # Primary key for uniquely identifying each telemetry record
    id = Column(Integer, primary_key=True, index=True)  # Auto-incrementing ID
    
    # Foreign key linking to the devices table
    device_id = Column(Integer, ForeignKey("devices.id"))  # References the id column in devices table
    
    # Measurement data
    value = Column(Float, nullable=False)  # The actual measurement value
    timestamp = Column(DateTime, default=datetime.utcnow)  # When the measurement was taken

    # Relationship with Device table (many-to-one)
    # Many telemetry records can belong to one device
    device = relationship("Device", back_populates="telemetry")