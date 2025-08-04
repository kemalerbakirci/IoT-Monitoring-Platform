"""
MQTT Service Module for IoT Device Communication
==============================================

This module handles MQTT communication with IoT devices.
MQTT is a lightweight messaging protocol perfect for IoT devices.

Key Concepts for Beginners:
--------------------------
1. MQTT (Message Queuing Telemetry Transport):
   - Lightweight publish/subscribe messaging protocol
   - Perfect for IoT devices with limited bandwidth
   - Uses topics to organize messages (like folders)

2. Publish/Subscribe Pattern:
   - Devices publish messages to topics
   - Our server subscribes to topics to receive messages
   - Broker handles message delivery

3. QoS (Quality of Service):
   - Level 0: At most once (fire and forget)
   - Level 1: At least once (acknowledged delivery)
   - Level 2: Exactly once (guaranteed delivery)

4. JSON Messages:
   - Standard format for IoT data exchange
   - Easy to parse and validate
   - Human-readable for debugging
"""

import json
import asyncio
import paho.mqtt.client as mqtt
from sqlalchemy.orm import Session
from app import crud, schemas
from app.database import SessionLocal
from app.websocket import manager
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv("../configure.env")

class MQTTService:
    """
    MQTT Service for handling IoT device communications.
    
    This service:
    - Connects to MQTT broker
    - Subscribes to telemetry topics
    - Processes incoming sensor data
    - Stores data in database
    - Broadcasts updates via WebSocket
    """
    
    def __init__(self):
        """Initialize MQTT service with configuration."""
        # MQTT Configuration from environment variables
        self.broker_host = os.getenv("MQTT_BROKER", "localhost")
        self.broker_port = int(os.getenv("MQTT_PORT", "1883"))
        self.topic = os.getenv("MQTT_TOPIC", "iot/telemetry")
        self.client_id = os.getenv("MQTT_CLIENT_ID", "iot_platform")
        self.username = os.getenv("MQTT_USERNAME", "")
        self.password = os.getenv("MQTT_PASSWORD", "")
        
        # Create MQTT client
        self.client = mqtt.Client(client_id=self.client_id)
        
        # Set up authentication if provided
        if self.username and self.password:
            self.client.username_pw_set(self.username, self.password)
        
        # Set up callback functions
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect
        
        # Flag to track connection status
        self.is_connected = False
    
    def on_connect(self, client, userdata, flags, rc):
        """
        Callback when MQTT client connects to broker.
        
        Args:
            client: MQTT client instance
            userdata: User data set in Client() or user_data_set()
            flags: Response flags sent by the broker
            rc: Connection result code
        """
        if rc == 0:
            print(f"✅ Connected to MQTT broker at {self.broker_host}:{self.broker_port}")
            self.is_connected = True
            
            # Subscribe to telemetry topic
            client.subscribe(self.topic)
            print(f"📡 Subscribed to topic: {self.topic}")
            
            # Subscribe to device-specific topics (pattern: iot/device/+/telemetry)
            client.subscribe("iot/device/+/telemetry")
            print("📡 Subscribed to device-specific topics: iot/device/+/telemetry")
            
        else:
            print(f"❌ Failed to connect to MQTT broker. Code: {rc}")
            self.is_connected = False
    
    def on_disconnect(self, client, userdata, rc):
        """
        Callback when MQTT client disconnects from broker.
        
        Args:
            client: MQTT client instance
            userdata: User data
            rc: Disconnection result code
        """
        print(f"🔌 Disconnected from MQTT broker. Code: {rc}")
        self.is_connected = False
    
    def on_message(self, client, userdata, msg):
        """
        Callback when a message is received from MQTT broker.
        
        This is where we process incoming telemetry data from IoT devices.
        
        Args:
            client: MQTT client instance
            userdata: User data
            msg: Message object containing topic and payload
        """
        try:
            # Decode the message payload
            topic = msg.topic
            payload = msg.payload.decode('utf-8')
            
            print(f"📨 Received message on topic '{topic}': {payload}")
            
            # Process the message asynchronously
            asyncio.create_task(self.process_telemetry_message(topic, payload))
            
        except Exception as e:
            print(f"❌ Error processing MQTT message: {e}")
    
    async def process_telemetry_message(self, topic: str, payload: str):
        """
        Process telemetry message and store in database.
        
        Expected message format:
        {
            "device_id": 1,
            "value": 25.3,
            "timestamp": "2024-01-01T12:00:00Z"  # optional
        }
        
        Args:
            topic: MQTT topic the message came from
            payload: JSON string containing telemetry data
        """
        db = SessionLocal()
        try:
            # Parse JSON payload
            data = json.loads(payload)
            
            # Validate required fields
            if not all(key in data for key in ['device_id', 'value']):
                print(f"❌ Invalid message format. Missing required fields: {payload}")
                return
            
            device_id = int(data['device_id'])
            value = float(data['value'])
            
            # Check if device exists
            device = crud.get_device(db, device_id)
            if not device:
                print(f"❌ Device not found: {device_id}")
                return
            
            # Create telemetry record
            telemetry_data = schemas.TelemetryCreate(value=value)
            telemetry = crud.create_telemetry(db, telemetry_data, device_id)
            
            print(f"✅ Stored telemetry: Device {device_id}, Value {value}")
            
            # Broadcast update via WebSocket
            await manager.send_telemetry_update(device_id, {
                "id": telemetry.id,
                "device_id": telemetry.device_id,
                "value": telemetry.value,
                "timestamp": telemetry.timestamp.isoformat()
            })
            
        except json.JSONDecodeError:
            print(f"❌ Invalid JSON payload: {payload}")
        except ValueError as e:
            print(f"❌ Invalid data format: {e}")
        except Exception as e:
            print(f"❌ Error processing telemetry message: {e}")
        finally:
            db.close()
    
    def start(self):
        """Start the MQTT service and connect to broker."""
        try:
            print(f"🚀 Starting MQTT service...")
            print(f"   Broker: {self.broker_host}:{self.broker_port}")
            print(f"   Topic: {self.topic}")
            
            # Connect to MQTT broker
            self.client.connect(self.broker_host, self.broker_port, 60)
            
            # Start the network loop in a separate thread
            self.client.loop_start()
            
        except Exception as e:
            print(f"❌ Failed to start MQTT service: {e}")
    
    def stop(self):
        """Stop the MQTT service and disconnect from broker."""
        try:
            print("🛑 Stopping MQTT service...")
            self.client.loop_stop()
            self.client.disconnect()
        except Exception as e:
            print(f"❌ Error stopping MQTT service: {e}")
    
    def publish_test_message(self, device_id: int, value: float):
        """
        Publish a test telemetry message (useful for testing).
        
        Args:
            device_id: ID of the device
            value: Sensor value to send
        """
        if not self.is_connected:
            print("❌ Cannot publish: Not connected to MQTT broker")
            return
        
        message = {
            "device_id": device_id,
            "value": value
        }
        
        self.client.publish(self.topic, json.dumps(message))
        print(f"📤 Published test message: {message}")

# Create global MQTT service instance
mqtt_service = MQTTService()
