"""
Test Suite for IoT Monitoring Platform API
========================================

This module contains comprehensive tests for all API endpoints.
Tests ensure our application works correctly and catches bugs early.

Key Testing Concepts for Beginners:
----------------------------------
1. Unit Tests: Test individual functions/components
2. Integration Tests: Test how components work together
3. Test Client: Simulates HTTP requests to our API
4. Fixtures: Reusable test data and setup
5. Assertions: Check if results match expectations

Testing Best Practices:
----------------------
- Test both success and failure scenarios
- Use meaningful test names
- Keep tests independent (no shared state)
- Test edge cases and error conditions
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from app import models

# Create in-memory SQLite database for testing
# This is faster and doesn't affect the real database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # Needed for SQLite
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def override_get_db():
    """
    Override the database dependency for testing.
    This ensures tests use the test database, not the real one.
    """
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

# Override the database dependency
app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def test_db():
    """
    Create a fresh database for each test.
    This ensures tests don't interfere with each other.
    """
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(test_db):
    """
    Create a test client for making HTTP requests.
    
    Args:
        test_db: Database fixture to ensure clean state
        
    Returns:
        TestClient: Client for making API requests
    """
    return TestClient(app)

@pytest.fixture
def sample_device_data():
    """
    Provide sample device data for tests.
    
    Returns:
        dict: Sample device data
    """
    return {
        "name": "Test Temperature Sensor",
        "type": "Temperature"
    }

@pytest.fixture
def sample_telemetry_data():
    """
    Provide sample telemetry data for tests.
    
    Returns:
        dict: Sample telemetry data
    """
    return {
        "value": 25.5
    }

class TestHealthCheck:
    """Test suite for health check endpoints."""
    
    def test_root_endpoint(self, client):
        """Test the root endpoint returns correct information."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert data["version"] == "1.0.0"
    
    def test_ping_endpoint(self, client):
        """Test the health check endpoint."""
        response = client.get("/ping")
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "pong"
        assert data["status"] == "healthy"

class TestDeviceAPI:
    """Test suite for device management endpoints."""
    
    def test_create_device(self, client, sample_device_data):
        """
        Test creating a new device.
        
        This test:
        1. Sends a POST request to create a device
        2. Checks the response status and data
        3. Verifies the device was assigned an ID
        """
        response = client.post("/devices/", json=sample_device_data)
        
        # Check response status
        assert response.status_code == 200
        
        # Check response data
        data = response.json()
        assert data["name"] == sample_device_data["name"]
        assert data["type"] == sample_device_data["type"]
        assert "id" in data
        assert "created_at" in data
        assert data["id"] == 1  # First device should have ID 1
    
    def test_create_device_missing_name(self, client):
        """Test creating a device without a name fails."""
        invalid_data = {"type": "Temperature"}
        response = client.post("/devices/", json=invalid_data)
        assert response.status_code == 422  # Validation error
    
    def test_create_device_missing_type(self, client):
        """Test creating a device without a type fails."""
        invalid_data = {"name": "Test Sensor"}
        response = client.post("/devices/", json=invalid_data)
        assert response.status_code == 422  # Validation error
    
    def test_get_devices_empty(self, client):
        """Test getting devices when none exist."""
        response = client.get("/devices/")
        assert response.status_code == 200
        data = response.json()
        assert data == []  # Should return empty list
    
    def test_get_devices_with_data(self, client, sample_device_data):
        """Test getting devices when some exist."""
        # First, create a device
        client.post("/devices/", json=sample_device_data)
        
        # Then get all devices
        response = client.get("/devices/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["name"] == sample_device_data["name"]
    
    def test_get_device_by_id(self, client, sample_device_data):
        """Test getting a specific device by ID."""
        # Create a device first
        create_response = client.post("/devices/", json=sample_device_data)
        device_id = create_response.json()["id"]
        
        # Get the device by ID
        response = client.get(f"/devices/{device_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == device_id
        assert data["name"] == sample_device_data["name"]
    
    def test_get_device_not_found(self, client):
        """Test getting a device that doesn't exist."""
        response = client.get("/devices/999")
        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()

class TestTelemetryAPI:
    """Test suite for telemetry endpoints."""
    
    def test_create_telemetry(self, client, sample_device_data, sample_telemetry_data):
        """
        Test creating telemetry for a device.
        
        This test:
        1. Creates a device first
        2. Adds telemetry data for that device
        3. Verifies the telemetry was stored correctly
        """
        # Create a device first
        device_response = client.post("/devices/", json=sample_device_data)
        device_id = device_response.json()["id"]
        
        # Add telemetry for the device
        response = client.post(
            f"/devices/{device_id}/telemetry",
            json=sample_telemetry_data
        )
        
        # Check response
        assert response.status_code == 200
        data = response.json()
        assert data["device_id"] == device_id
        assert data["value"] == sample_telemetry_data["value"]
        assert "id" in data
        assert "timestamp" in data
    
    def test_create_telemetry_device_not_found(self, client, sample_telemetry_data):
        """Test creating telemetry for a non-existent device."""
        response = client.post(
            "/devices/999/telemetry",
            json=sample_telemetry_data
        )
        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()
    
    def test_create_telemetry_invalid_value(self, client, sample_device_data):
        """Test creating telemetry with invalid value."""
        # Create a device first
        device_response = client.post("/devices/", json=sample_device_data)
        device_id = device_response.json()["id"]
        
        # Try to add invalid telemetry
        invalid_data = {"value": "not_a_number"}
        response = client.post(
            f"/devices/{device_id}/telemetry",
            json=invalid_data
        )
        assert response.status_code == 422  # Validation error
    
    def test_get_telemetry_empty(self, client, sample_device_data):
        """Test getting telemetry when none exists."""
        # Create a device first
        device_response = client.post("/devices/", json=sample_device_data)
        device_id = device_response.json()["id"]
        
        # Get telemetry (should be empty)
        response = client.get(f"/devices/{device_id}/telemetry")
        assert response.status_code == 200
        data = response.json()
        assert data == []
    
    def test_get_telemetry_with_data(self, client, sample_device_data, sample_telemetry_data):
        """Test getting telemetry when some exists."""
        # Create a device
        device_response = client.post("/devices/", json=sample_device_data)
        device_id = device_response.json()["id"]
        
        # Add telemetry
        client.post(f"/devices/{device_id}/telemetry", json=sample_telemetry_data)
        
        # Get telemetry
        response = client.get(f"/devices/{device_id}/telemetry")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["value"] == sample_telemetry_data["value"]
    
    def test_get_telemetry_device_not_found(self, client):
        """Test getting telemetry for a non-existent device."""
        response = client.get("/devices/999/telemetry")
        assert response.status_code == 404
    
    def test_get_telemetry_with_limit(self, client, sample_device_data, sample_telemetry_data):
        """Test getting telemetry with a limit parameter."""
        # Create a device
        device_response = client.post("/devices/", json=sample_device_data)
        device_id = device_response.json()["id"]
        
        # Add multiple telemetry readings
        for i in range(5):
            telemetry_data = {"value": 20.0 + i}
            client.post(f"/devices/{device_id}/telemetry", json=telemetry_data)
        
        # Get limited telemetry
        response = client.get(f"/devices/{device_id}/telemetry?limit=3")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        
        # Should be ordered by timestamp descending (newest first)
        assert data[0]["value"] == 24.0  # Last added
        assert data[1]["value"] == 23.0
        assert data[2]["value"] == 22.0

class TestIntegrationScenarios:
    """Integration tests that test complete workflows."""
    
    def test_complete_iot_workflow(self, client):
        """
        Test a complete IoT workflow:
        1. Create a device
        2. Add multiple telemetry readings
        3. Retrieve device information
        4. Retrieve telemetry history
        """
        # Step 1: Create a device
        device_data = {
            "name": "Living Room Temperature Sensor",
            "type": "Temperature"
        }
        device_response = client.post("/devices/", json=device_data)
        assert device_response.status_code == 200
        device_id = device_response.json()["id"]
        
        # Step 2: Add telemetry readings
        temperatures = [22.5, 23.1, 23.8, 24.2, 23.9]
        for temp in temperatures:
            telemetry_response = client.post(
                f"/devices/{device_id}/telemetry",
                json={"value": temp}
            )
            assert telemetry_response.status_code == 200
        
        # Step 3: Verify device exists and has correct info
        device_response = client.get(f"/devices/{device_id}")
        assert device_response.status_code == 200
        device_data_retrieved = device_response.json()
        assert device_data_retrieved["name"] == device_data["name"]
        
        # Step 4: Retrieve telemetry history
        telemetry_response = client.get(f"/devices/{device_id}/telemetry")
        assert telemetry_response.status_code == 200
        telemetry_data = telemetry_response.json()
        assert len(telemetry_data) == 5
        
        # Verify all temperatures are present (order might be different)
        retrieved_temps = [reading["value"] for reading in telemetry_data]
        for temp in temperatures:
            assert temp in retrieved_temps

# Test runner function
if __name__ == "__main__":
    pytest.main([__file__])
