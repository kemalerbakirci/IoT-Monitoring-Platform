# 📚 Complete API Reference

This document provides comprehensive documentation for all API endpoints in the IoT Monitoring Platform. The API follows RESTful principles and provides full CRUD operations for managing IoT devices and telemetry data.

## 📋 Table of Contents

1. [Base URL & Authentication](#base-url--authentication)
2. [Request/Response Format](#requestresponse-format)
3. [Error Handling](#error-handling)
4. [Device Management API](#device-management-api)
5. [Telemetry Data API](#telemetry-data-api)
6. [WebSocket API](#websocket-api)
7. [Health Check API](#health-check-api)
8. [Rate Limiting](#rate-limiting)
9. [API Examples](#api-examples)
10. [SDK & Client Libraries](#sdk--client-libraries)

## 🌐 Base URL & Authentication

### Base URL
```
Local Development: http://localhost:8000
Production: https://your-domain.com/api
```

### Authentication
Currently, the API operates without authentication for development purposes. In production environments, implement:

- **JWT Bearer Tokens**: For user authentication
- **API Keys**: For IoT device authentication
- **OAuth 2.0**: For third-party integrations

```http
Authorization: Bearer <jwt_token>
# or
X-API-Key: <api_key>
```

## 📄 Request/Response Format

### Content Types
- **Request**: `application/json`
- **Response**: `application/json`

### Standard Headers
```http
Content-Type: application/json
Accept: application/json
User-Agent: YourApp/1.0
```

### Response Structure
All API responses follow a consistent structure:

#### Success Response
```json
{
    "id": 1,
    "name": "Living Room Temperature",
    "type": "Temperature Sensor",
    "created_at": "2025-08-04T12:00:00Z",
    "updated_at": "2025-08-04T12:00:00Z",
    "is_active": true
}
```

#### List Response
```json
[
    {
        "id": 1,
        "name": "Living Room Temperature",
        "type": "Temperature Sensor",
        "created_at": "2025-08-04T12:00:00Z"
    },
    {
        "id": 2,
        "name": "Kitchen Humidity",
        "type": "Humidity Sensor",
        "created_at": "2025-08-04T12:01:00Z"
    }
]
```

## ❌ Error Handling

### Standard HTTP Status Codes
- **200 OK**: Request successful
- **201 Created**: Resource created successfully
- **204 No Content**: Request successful, no content returned
- **400 Bad Request**: Invalid request data
- **401 Unauthorized**: Authentication required
- **403 Forbidden**: Access denied
- **404 Not Found**: Resource not found
- **422 Unprocessable Entity**: Validation error
- **429 Too Many Requests**: Rate limit exceeded
- **500 Internal Server Error**: Server error

### Error Response Format
```json
{
    "detail": "Device not found",
    "status_code": 404,
    "timestamp": "2025-08-04T12:00:00Z",
    "path": "/devices/999",
    "method": "GET"
}
```

### Validation Error Response
```json
{
    "detail": [
        {
            "type": "string_too_short",
            "loc": ["body", "name"],
            "msg": "String should have at least 1 character",
            "input": "",
            "ctx": {"min_length": 1}
        }
    ]
}
```

## 📱 Device Management API

### Data Models

#### Device Object
```json
{
    "id": 1,
    "name": "Living Room Temperature",
    "type": "Temperature Sensor",
    "created_at": "2025-08-04T12:00:00Z",
    "updated_at": "2025-08-04T12:00:00Z",
    "is_active": true,
    "location": "Living Room",
    "metadata": {
        "manufacturer": "SensorCorp",
        "model": "TC-100",
        "firmware_version": "1.2.3"
    }
}
```

#### Device Create Request
```json
{
    "name": "Kitchen Humidity Sensor",
    "type": "Humidity Sensor",
    "location": "Kitchen",
    "metadata": {
        "manufacturer": "HumiTech",
        "model": "HS-200"
    }
}
```

### Endpoints

#### List All Devices
```http
GET /devices/
```

**Query Parameters:**
- `limit` (int, optional): Maximum number of devices to return (default: 100, max: 1000)
- `offset` (int, optional): Number of devices to skip (default: 0)
- `type` (string, optional): Filter by device type
- `is_active` (bool, optional): Filter by active status
- `search` (string, optional): Search in device name and type

**Example Request:**
```http
GET /devices/?limit=10&offset=0&type=Temperature%20Sensor&is_active=true
```

**Response:**
```json
[
    {
        "id": 1,
        "name": "Living Room Temperature",
        "type": "Temperature Sensor",
        "created_at": "2025-08-04T12:00:00Z",
        "is_active": true
    }
]
```

#### Create New Device
```http
POST /devices/
```

**Request Body:**
```json
{
    "name": "Garden Temperature Sensor",
    "type": "Temperature Sensor",
    "location": "Garden",
    "metadata": {
        "manufacturer": "OutdoorTech",
        "model": "OT-300",
        "ip_address": "192.168.1.100"
    }
}
```

**Response (201 Created):**
```json
{
    "id": 3,
    "name": "Garden Temperature Sensor",
    "type": "Temperature Sensor",
    "location": "Garden",
    "created_at": "2025-08-04T12:30:00Z",
    "updated_at": "2025-08-04T12:30:00Z",
    "is_active": true,
    "metadata": {
        "manufacturer": "OutdoorTech",
        "model": "OT-300",
        "ip_address": "192.168.1.100"
    }
}
```

#### Get Device by ID
```http
GET /devices/{device_id}
```

**Path Parameters:**
- `device_id` (int): Device ID

**Response (200 OK):**
```json
{
    "id": 1,
    "name": "Living Room Temperature",
    "type": "Temperature Sensor",
    "created_at": "2025-08-04T12:00:00Z",
    "updated_at": "2025-08-04T12:00:00Z",
    "is_active": true,
    "telemetry_count": 1543,
    "last_seen": "2025-08-04T12:29:00Z"
}
```

#### Update Device
```http
PUT /devices/{device_id}
```

**Path Parameters:**
- `device_id` (int): Device ID

**Request Body:**
```json
{
    "name": "Living Room Temperature & Humidity",
    "type": "Multi Sensor",
    "location": "Living Room",
    "is_active": true,
    "metadata": {
        "capabilities": ["temperature", "humidity"],
        "updated_firmware": "2.1.0"
    }
}
```

**Response (200 OK):**
```json
{
    "id": 1,
    "name": "Living Room Temperature & Humidity",
    "type": "Multi Sensor",
    "location": "Living Room",
    "updated_at": "2025-08-04T12:35:00Z",
    "is_active": true,
    "metadata": {
        "capabilities": ["temperature", "humidity"],
        "updated_firmware": "2.1.0"
    }
}
```

#### Delete Device
```http
DELETE /devices/{device_id}
```

**Path Parameters:**
- `device_id` (int): Device ID

**Response (204 No Content)**

**Note:** Deleting a device will also delete all associated telemetry data due to cascade delete constraint.

## 📊 Telemetry Data API

### Data Models

#### Telemetry Object
```json
{
    "id": 1,
    "device_id": 1,
    "value": 23.5,
    "timestamp": "2025-08-04T12:00:00Z",
    "unit": "°C",
    "metadata": {
        "sensor_id": "temp_01",
        "accuracy": 0.1,
        "calibrated": true
    }
}
```

#### Telemetry Create Request
```json
{
    "value": 24.2,
    "unit": "°C",
    "metadata": {
        "sensor_id": "temp_01",
        "battery_level": 85
    }
}
```

### Endpoints

#### Get Device Telemetry
```http
GET /devices/{device_id}/telemetry
```

**Path Parameters:**
- `device_id` (int): Device ID

**Query Parameters:**
- `limit` (int, optional): Maximum number of records (default: 100, max: 10000)
- `offset` (int, optional): Number of records to skip (default: 0)
- `start_date` (string, optional): Start date (ISO 8601 format)
- `end_date` (string, optional): End date (ISO 8601 format)
- `order` (string, optional): Sort order - "asc" or "desc" (default: "desc")

**Example Request:**
```http
GET /devices/1/telemetry?limit=50&start_date=2025-08-01T00:00:00Z&end_date=2025-08-04T23:59:59Z&order=desc
```

**Response (200 OK):**
```json
[
    {
        "id": 100,
        "device_id": 1,
        "value": 24.2,
        "timestamp": "2025-08-04T12:29:00Z",
        "unit": "°C",
        "metadata": {
            "sensor_id": "temp_01",
            "battery_level": 85
        }
    },
    {
        "id": 99,
        "device_id": 1,
        "value": 23.8,
        "timestamp": "2025-08-04T12:28:00Z",
        "unit": "°C",
        "metadata": {
            "sensor_id": "temp_01",
            "battery_level": 85
        }
    }
]
```

#### Add Telemetry Data
```http
POST /devices/{device_id}/telemetry
```

**Path Parameters:**
- `device_id` (int): Device ID

**Request Body:**
```json
{
    "value": 25.7,
    "unit": "°C",
    "metadata": {
        "sensor_id": "temp_01",
        "battery_level": 82,
        "signal_strength": -45
    }
}
```

**Response (201 Created):**
```json
{
    "id": 101,
    "device_id": 1,
    "value": 25.7,
    "timestamp": "2025-08-04T12:30:15Z",
    "unit": "°C",
    "metadata": {
        "sensor_id": "temp_01",
        "battery_level": 82,
        "signal_strength": -45
    }
}
```

#### Get Telemetry Statistics
```http
GET /devices/{device_id}/telemetry/statistics
```

**Path Parameters:**
- `device_id` (int): Device ID

**Query Parameters:**
- `start_date` (string, optional): Start date for statistics
- `end_date` (string, optional): End date for statistics
- `interval` (string, optional): Aggregation interval - "hour", "day", "week", "month"

**Response (200 OK):**
```json
{
    "device_id": 1,
    "period": {
        "start_date": "2025-08-01T00:00:00Z",
        "end_date": "2025-08-04T23:59:59Z"
    },
    "statistics": {
        "count": 1543,
        "min_value": 18.2,
        "max_value": 28.7,
        "avg_value": 23.4,
        "median_value": 23.5,
        "std_deviation": 2.1
    },
    "trends": {
        "hourly_avg": [
            {"hour": "2025-08-04T12:00:00Z", "avg_value": 24.1, "count": 60},
            {"hour": "2025-08-04T13:00:00Z", "avg_value": 24.8, "count": 60}
        ]
    }
}
```

#### Get Recent Telemetry (All Devices)
```http
GET /telemetry/recent
```

**Query Parameters:**
- `limit` (int, optional): Maximum number of records (default: 100)
- `minutes` (int, optional): Recent data within X minutes (default: 60)

**Response (200 OK):**
```json
[
    {
        "id": 101,
        "device_id": 1,
        "device_name": "Living Room Temperature",
        "value": 25.7,
        "timestamp": "2025-08-04T12:30:15Z",
        "unit": "°C"
    },
    {
        "id": 85,
        "device_id": 2,
        "device_name": "Kitchen Humidity",
        "value": 67.2,
        "timestamp": "2025-08-04T12:29:45Z",
        "unit": "%"
    }
]
```

## 🔌 WebSocket API

### Connection Endpoints

#### General Real-time Updates
```
ws://localhost:8000/ws
```

#### Device-specific Updates
```
ws://localhost:8000/ws/device/{device_id}
```

### Message Types

#### Telemetry Update Message
```json
{
    "type": "telemetry_update",
    "device_id": 1,
    "data": {
        "id": 101,
        "value": 25.7,
        "timestamp": "2025-08-04T12:30:15Z",
        "unit": "°C",
        "metadata": {
            "sensor_id": "temp_01",
            "battery_level": 82
        }
    }
}
```

#### Device Status Message
```json
{
    "type": "device_status",
    "device_id": 1,
    "status": "online",
    "last_seen": "2025-08-04T12:30:15Z",
    "metadata": {
        "ip_address": "192.168.1.100",
        "signal_strength": -45
    }
}
```

#### System Alert Message
```json
{
    "type": "system_alert",
    "level": "warning",
    "message": "Device 1 battery level low (15%)",
    "timestamp": "2025-08-04T12:30:15Z",
    "device_id": 1
}
```

### Client Implementation Examples

#### JavaScript/Browser
```javascript
const ws = new WebSocket('ws://localhost:8000/ws');

ws.onopen = function(event) {
    console.log('Connected to WebSocket');
};

ws.onmessage = function(event) {
    const message = JSON.parse(event.data);
    
    switch(message.type) {
        case 'telemetry_update':
            updateChart(message.device_id, message.data);
            break;
        case 'device_status':
            updateDeviceStatus(message.device_id, message.status);
            break;
        case 'system_alert':
            showAlert(message.level, message.message);
            break;
    }
};

ws.onerror = function(error) {
    console.error('WebSocket error:', error);
};

ws.onclose = function(event) {
    console.log('WebSocket connection closed');
    // Implement reconnection logic
};
```

#### Python Client
```python
import asyncio
import websockets
import json

async def listen_to_updates():
    uri = "ws://localhost:8000/ws"
    
    async with websockets.connect(uri) as websocket:
        async for message in websocket:
            data = json.loads(message)
            
            if data['type'] == 'telemetry_update':
                print(f"Device {data['device_id']}: {data['data']['value']}")
            elif data['type'] == 'device_status':
                print(f"Device {data['device_id']} is {data['status']}")

asyncio.run(listen_to_updates())
```

## 🏥 Health Check API

#### System Health Check
```http
GET /health
```

**Response (200 OK):**
```json
{
    "status": "healthy",
    "timestamp": "2025-08-04T12:30:15Z",
    "version": "1.0.0",
    "uptime_seconds": 86400,
    "services": {
        "database": {
            "status": "healthy",
            "response_time_ms": 5,
            "connections": {
                "active": 3,
                "total": 20
            }
        },
        "mqtt": {
            "status": "healthy",
            "broker_host": "mqtt-broker",
            "connected_clients": 15
        },
        "cache": {
            "status": "healthy",
            "memory_usage": "45%"
        }
    },
    "metrics": {
        "requests_per_minute": 120,
        "active_devices": 25,
        "telemetry_points_today": 86400
    }
}
```

#### Database Health Check
```http
GET /health/database
```

**Response (200 OK):**
```json
{
    "status": "healthy",
    "response_time_ms": 5,
    "connections": {
        "active": 3,
        "idle": 17,
        "total": 20
    },
    "tables": {
        "devices": 25,
        "telemetry": 125000
    }
}
```

## 🚦 Rate Limiting

### Default Limits
- **General API**: 1000 requests per hour per IP
- **Telemetry POST**: 10 requests per minute per device
- **WebSocket connections**: 10 concurrent connections per IP

### Rate Limit Headers
```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1623456789
X-RateLimit-Window: 3600
```

### Rate Limit Exceeded Response
```json
{
    "detail": "Rate limit exceeded",
    "status_code": 429,
    "retry_after": 60,
    "limit": 1000,
    "window": 3600
}
```

## 💡 API Examples

### Complete Device Workflow

#### 1. Create a new device
```bash
curl -X POST "http://localhost:8000/devices/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Smart Thermostat",
    "type": "Temperature Control",
    "location": "Living Room",
    "metadata": {
      "manufacturer": "SmartHome Inc",
      "model": "TH-500",
      "capabilities": ["temperature", "humidity", "heating_control"]
    }
  }'
```

#### 2. Add telemetry data
```bash
curl -X POST "http://localhost:8000/devices/1/telemetry" \
  -H "Content-Type: application/json" \
  -d '{
    "value": 22.5,
    "unit": "°C",
    "metadata": {
      "heating_status": "off",
      "target_temperature": 23.0,
      "humidity": 45.2
    }
  }'
```

#### 3. Get device statistics
```bash
curl "http://localhost:8000/devices/1/telemetry/statistics?start_date=2025-08-01T00:00:00Z&interval=hour"
```

### Batch Operations

#### Add multiple telemetry readings
```bash
curl -X POST "http://localhost:8000/devices/1/telemetry/batch" \
  -H "Content-Type: application/json" \
  -d '[
    {"value": 22.1, "timestamp": "2025-08-04T12:00:00Z"},
    {"value": 22.3, "timestamp": "2025-08-04T12:01:00Z"},
    {"value": 22.5, "timestamp": "2025-08-04T12:02:00Z"}
  ]'
```

## 📦 SDK & Client Libraries

### JavaScript/TypeScript SDK
```typescript
import { IoTClient } from '@iot-platform/js-sdk';

const client = new IoTClient({
    baseURL: 'http://localhost:8000',
    apiKey: 'your-api-key' // if authentication is enabled
});

// Create device
const device = await client.devices.create({
    name: 'Temperature Sensor',
    type: 'sensor'
});

// Add telemetry
await client.telemetry.add(device.id, {
    value: 23.5,
    unit: '°C'
});

// Listen to real-time updates
client.onTelemetryUpdate((data) => {
    console.log('New reading:', data);
});
```

### Python SDK
```python
from iot_platform_sdk import IoTClient

client = IoTClient(
    base_url="http://localhost:8000",
    api_key="your-api-key"  # if authentication is enabled
)

# Create device
device = client.devices.create(
    name="Temperature Sensor",
    type="sensor"
)

# Add telemetry
client.telemetry.add(
    device_id=device.id,
    value=23.5,
    unit="°C"
)

# Get statistics
stats = client.telemetry.get_statistics(
    device_id=device.id,
    start_date="2025-08-01T00:00:00Z"
)
```

### cURL Examples Collection

#### Device Management
```bash
# List devices with filtering
curl "http://localhost:8000/devices/?type=Temperature%20Sensor&limit=10"

# Get device details
curl "http://localhost:8000/devices/1"

# Update device
curl -X PUT "http://localhost:8000/devices/1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Sensor Name"}'

# Delete device
curl -X DELETE "http://localhost:8000/devices/1"
```

#### Telemetry Operations
```bash
# Get recent telemetry
curl "http://localhost:8000/devices/1/telemetry?limit=100&order=desc"

# Get telemetry with date range
curl "http://localhost:8000/devices/1/telemetry?start_date=2025-08-01T00:00:00Z&end_date=2025-08-04T23:59:59Z"

# Add telemetry reading
curl -X POST "http://localhost:8000/devices/1/telemetry" \
  -H "Content-Type: application/json" \
  -d '{"value": 24.5, "unit": "°C"}'
```

## 🔧 API Testing

### Automated Testing with pytest
```python
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_device():
    response = client.post("/devices/", json={
        "name": "Test Device",
        "type": "Test Sensor"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Device"
    assert "id" in data

def test_add_telemetry():
    # First create a device
    device_response = client.post("/devices/", json={
        "name": "Test Device",
        "type": "Test Sensor"
    })
    device_id = device_response.json()["id"]
    
    # Add telemetry
    response = client.post(f"/devices/{device_id}/telemetry", json={
        "value": 25.0
    })
    assert response.status_code == 201
    data = response.json()
    assert data["value"] == 25.0
    assert data["device_id"] == device_id
```

### Postman Collection
A comprehensive Postman collection is available with pre-configured requests for all endpoints. Import the collection from:
```
/docs/postman/IoT-Platform-API.postman_collection.json
```

---

This API reference provides complete documentation for integrating with the IoT Monitoring Platform. For additional support or questions, please refer to the project's GitHub repository or contact the development team.

*Last updated: August 4, 2025*
