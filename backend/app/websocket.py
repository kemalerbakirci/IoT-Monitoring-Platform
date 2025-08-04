"""
WebSocket Module for Real-Time Telemetry Updates
==============================================

This module handles real-time communication between the backend and frontend.
WebSockets allow bidirectional communication, perfect for live sensor data.

Key Concepts for Beginners:
--------------------------
1. WebSocket vs HTTP:
   - HTTP: Request-Response (like asking a question and getting an answer)
   - WebSocket: Persistent connection (like having a phone call)

2. Real-time Updates:
   - Server can push data to client instantly
   - No need for client to keep asking for updates
   - Perfect for live sensor readings, chat apps, etc.

3. Connection Manager:
   - Keeps track of all connected clients
   - Can broadcast messages to all or specific clients
   - Handles connection/disconnection events

4. JSON Messages:
   - We send data as JSON strings
   - Easy to parse on both ends
   - Standard format for web applications
"""

import json
import asyncio
from typing import List, Dict, Any
from fastapi import WebSocket, WebSocketDisconnect
from datetime import datetime

class ConnectionManager:
    """
    Manages WebSocket connections for real-time telemetry updates.
    
    This class:
    - Keeps track of all connected clients
    - Sends messages to specific clients or broadcasts to all
    - Handles when clients connect or disconnect
    """
    
    def __init__(self):
        """Initialize the connection manager with an empty list of connections."""
        # List to store all active WebSocket connections
        self.active_connections: List[WebSocket] = []
        
        # Dictionary to store device subscriptions
        # Format: {device_id: [list_of_websockets_subscribed_to_this_device]}
        self.device_subscriptions: Dict[int, List[WebSocket]] = {}
    
    async def connect(self, websocket: WebSocket, device_id: int = None):
        """
        Accept a new WebSocket connection and add it to our tracking.
        
        Args:
            websocket: The WebSocket connection object
            device_id: Optional device ID to subscribe to specific device updates
        """
        # Accept the WebSocket connection
        await websocket.accept()
        
        # Add to our list of active connections
        self.active_connections.append(websocket)
        
        # If subscribing to a specific device
        if device_id:
            if device_id not in self.device_subscriptions:
                self.device_subscriptions[device_id] = []
            self.device_subscriptions[device_id].append(websocket)
        
        print(f"New WebSocket connection established. Total connections: {len(self.active_connections)}")
        
        # Send welcome message
        await self.send_personal_message({
            "type": "connection_established",
            "message": "Connected to IoT Platform",
            "timestamp": datetime.utcnow().isoformat(),
            "subscribed_device": device_id
        }, websocket)
    
    def disconnect(self, websocket: WebSocket):
        """
        Remove a WebSocket connection from our tracking.
        
        Args:
            websocket: The WebSocket connection to remove
        """
        # Remove from active connections
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        
        # Remove from device subscriptions
        for device_id, connections in self.device_subscriptions.items():
            if websocket in connections:
                connections.remove(websocket)
        
        print(f"WebSocket connection closed. Remaining connections: {len(self.active_connections)}")
    
    async def send_personal_message(self, message: Dict[str, Any], websocket: WebSocket):
        """
        Send a message to a specific WebSocket connection.
        
        Args:
            message: Dictionary containing the message data
            websocket: The WebSocket to send the message to
        """
        try:
            # Convert message to JSON string and send
            await websocket.send_text(json.dumps(message))
        except Exception as e:
            print(f"Error sending personal message: {e}")
            # If sending fails, the connection is probably broken
            self.disconnect(websocket)
    
    async def broadcast(self, message: Dict[str, Any]):
        """
        Send a message to all connected WebSocket clients.
        
        Args:
            message: Dictionary containing the message data
        """
        if not self.active_connections:
            return  # No connections to broadcast to
        
        # Create list of send tasks
        disconnect_list = []
        
        for connection in self.active_connections:
            try:
                await connection.send_text(json.dumps(message))
            except Exception as e:
                print(f"Error broadcasting to connection: {e}")
                # Mark for disconnection
                disconnect_list.append(connection)
        
        # Clean up broken connections
        for connection in disconnect_list:
            self.disconnect(connection)
    
    async def broadcast_to_device_subscribers(self, device_id: int, message: Dict[str, Any]):
        """
        Send a message to all clients subscribed to a specific device.
        
        Args:
            device_id: The device ID to send updates for
            message: Dictionary containing the message data
        """
        if device_id not in self.device_subscriptions:
            return  # No subscribers for this device
        
        subscribers = self.device_subscriptions[device_id].copy()
        disconnect_list = []
        
        for websocket in subscribers:
            try:
                await websocket.send_text(json.dumps(message))
            except Exception as e:
                print(f"Error sending to device subscriber: {e}")
                disconnect_list.append(websocket)
        
        # Clean up broken connections
        for websocket in disconnect_list:
            self.disconnect(websocket)
    
    async def send_telemetry_update(self, device_id: int, telemetry_data: Dict[str, Any]):
        """
        Send a telemetry update to relevant subscribers.
        
        Args:
            device_id: The device that sent the telemetry
            telemetry_data: The telemetry data to broadcast
        """
        message = {
            "type": "telemetry_update",
            "device_id": device_id,
            "data": telemetry_data,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Send to device-specific subscribers
        await self.broadcast_to_device_subscribers(device_id, message)
        
        # Also broadcast to all connections (for dashboard views)
        await self.broadcast(message)

# Create a global connection manager instance
# This will be shared across the entire application
manager = ConnectionManager()
