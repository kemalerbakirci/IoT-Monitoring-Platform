from pydantic import BaseModel
from datetime import datetime

# =======================
# Device Schemas
# =======================
class DeviceBase(BaseModel):
    name: str
    type: str

class DeviceCreate(DeviceBase):
    pass

class Device(DeviceBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


# =======================
# Telemetry Schemas
# =======================
class TelemetryBase(BaseModel):
    """Base schema for telemetry data"""
    value: float

class TelemetryCreate(TelemetryBase):
    """Schema for creating telemetry records"""
    pass

class TelemetryResponse(TelemetryBase):
    """Schema for telemetry response including all fields"""
    id: int
    device_id: int
    timestamp: datetime

    class Config:
        orm_mode = True
        from_attributes = True  # For Pydantic v2 compatibility