"""
IoT Monitoring Platform - Main Application
========================================

This is the main entry point of the FastAPI application.
It sets up the complete IoT platform with REST API, WebSockets, and MQTT.

Key Components:
--------------
1. REST API: HTTP endpoints for CRUD operations
2. WebSocket: Real-time communication for live updates
3. MQTT: Communication with IoT devices
4. Database: PostgreSQL for data persistence

For Beginners:
-------------
- FastAPI automatically generates API documentation
- Visit /docs for interactive API documentation
- Visit /redoc for alternative documentation format
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from app.routes import devices, telemetry
from app.websocket import manager
from app.mqtt_service import mqtt_service
from app.database import init_db
import asyncio
import uvicorn

# Initialize FastAPI application with comprehensive metadata
app = FastAPI(
    title="IoT Monitoring Platform",
    description="""
    A complete IoT monitoring platform with:
    
    * **Device Management**: Register and manage IoT devices
    * **Telemetry Storage**: Store and retrieve sensor data
    * **Real-time Updates**: WebSocket for live data streaming
    * **MQTT Integration**: Communicate with IoT devices
    * **API Documentation**: Interactive docs at /docs
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.get("/")
def root():
    """
    Root endpoint - provides basic platform information.
    
    Returns:
        dict: Platform information and available endpoints
    """
    return {
        "message": "Welcome to IoT Monitoring Platform",
        "version": "1.0.0",
        "documentation": "/docs",
        "health_check": "/ping",
        "websocket": "/ws",
        "api_endpoints": {
            "devices": "/devices",
            "telemetry": "/devices/{device_id}/telemetry"
        }
    }

@app.get("/ping")
def ping():
    """
    Health check endpoint.
    
    This endpoint can be used to:
    - Verify the API is running
    - Check system health
    - Use in load balancer configurations
    - Monitor uptime in production
    
    Returns:
        dict: Simple response indicating the service is alive
    """
    return {
        "message": "pong",
        "status": "healthy",
        "mqtt_connected": mqtt_service.is_connected
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, device_id: int = None):
    """
    WebSocket endpoint for real-time telemetry updates.
    
    This endpoint allows clients to receive real-time updates when:
    - New telemetry data arrives from devices
    - Device status changes
    - System events occur
    
    Usage Examples:
    - Connect to all updates: ws://localhost:8000/ws
    - Connect to specific device: ws://localhost:8000/ws?device_id=1
    
    Args:
        websocket: WebSocket connection object
        device_id: Optional device ID to subscribe to specific device updates
    """
    await manager.connect(websocket, device_id)
    try:
        while True:
            # Keep the connection alive and listen for client messages
            data = await websocket.receive_text()
            
            # Echo received message back (for testing)
            await manager.send_personal_message({
                "type": "echo",
                "message": f"Received: {data}"
            }, websocket)
            
    except WebSocketDisconnect:
        # Client disconnected
        manager.disconnect(websocket)
        print("WebSocket client disconnected")

@app.on_event("startup")
async def startup_event():
    """
    Application startup event handler.
    
    This function runs when the application starts up.
    It initializes:
    - Database tables
    - MQTT service connection
    - Any other startup tasks
    """
    print("🚀 Starting IoT Monitoring Platform...")
    
    # Initialize database (create tables if they don't exist)
    try:
        init_db()
        print("✅ Database initialized successfully")
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
    
    # Start MQTT service
    try:
        mqtt_service.start()
        print("✅ MQTT service started successfully")
    except Exception as e:
        print(f"❌ MQTT service failed to start: {e}")
    
    print("🎉 IoT Monitoring Platform is ready!")

@app.on_event("shutdown")
async def shutdown_event():
    """
    Application shutdown event handler.
    
    This function runs when the application is shutting down.
    It performs cleanup tasks like:
    - Closing MQTT connections
    - Cleaning up resources
    """
    print("🛑 Shutting down IoT Monitoring Platform...")
    
    # Stop MQTT service
    try:
        mqtt_service.stop()
        print("✅ MQTT service stopped")
    except Exception as e:
        print(f"❌ Error stopping MQTT service: {e}")
    
    print("👋 IoT Monitoring Platform shutdown complete")

# Register API routes with prefix and tags
# Device management routes
app.include_router(
    router=devices.router,
    prefix="/devices",
    tags=["Devices"]
)

# Telemetry routes - nested under /devices since they're device-specific
app.include_router(
    router=telemetry.router,
    prefix="/devices",
    tags=["Telemetry"]
)

# Development server (only used when running this file directly)
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Auto-reload on code changes (development only)
    )