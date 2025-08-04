# 🏗️ Technical Architecture Guide

This document provides a comprehensive overview of the IoT Monitoring Platform's technical architecture, design patterns, and implementation details.

## 📋 Table of Contents

1. [System Overview](#system-overview)
2. [Architecture Patterns](#architecture-patterns)
3. [Component Details](#component-details)
4. [Data Flow](#data-flow)
5. [Technology Stack](#technology-stack)
6. [Database Design](#database-design)
7. [API Design](#api-design)
8. [Real-time Communication](#real-time-communication)
9. [Security Architecture](#security-architecture)
10. [Scalability Considerations](#scalability-considerations)

## 🌐 System Overview

The IoT Monitoring Platform follows a modern microservices architecture designed for scalability, maintainability, and real-time performance.

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Client Layer                             │
├─────────────────────────────────────────────────────────────────┤
│  Web Browser  │  Mobile App  │  IoT Devices  │  API Clients    │
└─────────────────┬───────────────┬──────────────┬─────────────────┘
                  │               │              │
                  ▼               ▼              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Presentation Layer                           │
├─────────────────────────────────────────────────────────────────┤
│              React Frontend (Port 3000)                        │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐              │
│  │   Device    │ │ Telemetry   │ │ Real-time   │              │
│  │ Management  │ │ Dashboard   │ │ WebSocket   │              │
│  └─────────────┘ └─────────────┘ └─────────────┘              │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Gateway Layer                               │
├─────────────────────────────────────────────────────────────────┤
│                  Nginx Reverse Proxy                           │
│  ┌─────────────────┐    ┌─────────────────┐                   │
│  │  Static Assets  │    │   API Gateway   │                   │
│  │   (React SPA)   │    │  (Load Balance) │                   │
│  └─────────────────┘    └─────────────────┘                   │
└─────────────────┬───────────────┬─────────────────────────────────┘
                  │               │
                  ▼               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Application Layer                            │
├─────────────────────────────────────────────────────────────────┤
│              FastAPI Backend (Port 8000)                       │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐              │
│  │    REST     │ │  WebSocket  │ │    MQTT     │              │
│  │     API     │ │   Handler   │ │  Consumer   │              │
│  └─────────────┘ └─────────────┘ └─────────────┘              │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐              │
│  │ Device CRUD │ │ Telemetry   │ │ Background  │              │
│  │  Operations │ │  Processing │ │   Tasks     │              │
│  └─────────────┘ └─────────────┘ └─────────────┘              │
└─────────────────┬───────────────┬─────────────────────────────────┘
                  │               │
                  ▼               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Data & Message Layer                         │
├─────────────────────────────────────────────────────────────────┤
│ PostgreSQL Database    │  Eclipse Mosquitto MQTT Broker        │
│    (Port 5432)         │     (Ports 1883/9001)                 │
│  ┌─────────────────┐   │   ┌─────────────────┐                │
│  │    Devices      │   │   │   Device Data   │                │
│  │   Telemetry     │   │   │   Pub/Sub       │                │
│  │   Metadata      │   │   │   QoS Levels    │                │
│  └─────────────────┘   │   └─────────────────┘                │
└─────────────────────────────────────────────────────────────────┘
```

## 🎯 Architecture Patterns

### 1. Microservices Architecture
- **Service Isolation**: Each component runs in its own container
- **Independent Scaling**: Services can be scaled independently
- **Technology Diversity**: Different services can use optimal technologies
- **Fault Tolerance**: Failure in one service doesn't affect others

### 2. Event-Driven Architecture
- **MQTT Messaging**: Asynchronous communication between IoT devices
- **WebSocket Events**: Real-time updates to frontend clients
- **Database Events**: Trigger-based notifications for data changes

### 3. Layered Architecture
- **Presentation Layer**: User interfaces and API gateways
- **Application Layer**: Business logic and service orchestration
- **Data Layer**: Persistent storage and message brokers

### 4. Repository Pattern
- **Data Abstraction**: Clean separation between business logic and data access
- **Testability**: Easy mocking of data layer for unit tests
- **Flexibility**: Easy to switch between different data sources

## 🔧 Component Details

### Frontend (React + Nginx)

#### React Application Structure
```
src/
├── components/           # Reusable UI components
│   ├── DeviceCard.jsx   # Device display component
│   ├── Chart.jsx        # Telemetry visualization
│   └── Navigation.jsx   # App navigation
├── pages/               # Page-level components
│   ├── DeviceList.jsx   # Device management page
│   └── LiveTelemetry.jsx # Real-time dashboard
├── services/            # API communication
│   ├── api.js           # HTTP client setup
│   ├── deviceService.js # Device API calls
│   └── websocket.js     # WebSocket management
├── utils/               # Utility functions
│   ├── formatters.js    # Data formatting
│   └── validators.js    # Input validation
└── App.jsx              # Main application component
```

#### State Management
- **React Hooks**: useState, useEffect for local state
- **Context API**: Global state for user settings and theme
- **Real-time Updates**: WebSocket integration for live data

#### Performance Optimizations
- **Code Splitting**: Dynamic imports for route-based splitting
- **Memoization**: React.memo and useMemo for expensive calculations
- **Bundle Optimization**: Vite's tree-shaking and minification

### Backend (FastAPI)

#### Application Structure
```
app/
├── main.py              # Application entry point
├── database.py          # Database configuration
├── models.py            # SQLAlchemy ORM models
├── schemas.py           # Pydantic data validation
├── crud.py              # Database operations
├── routes/              # API route handlers
│   ├── devices.py       # Device endpoints
│   └── telemetry.py     # Telemetry endpoints
├── websocket.py         # WebSocket connection manager
├── mqtt_service.py      # MQTT client and handlers
└── middleware/          # Custom middleware
    ├── cors.py          # CORS configuration
    └── logging.py       # Request logging
```

#### API Design Principles
- **RESTful Design**: Standard HTTP methods and status codes
- **Resource-Based URLs**: Clear, hierarchical URL structure
- **Consistent Responses**: Standardized response formats
- **Error Handling**: Comprehensive error responses with details

#### Asynchronous Processing
- **FastAPI Async Support**: Non-blocking I/O operations
- **Background Tasks**: Asynchronous data processing
- **Connection Pooling**: Efficient database connection management

### Database (PostgreSQL)

#### Schema Design
```sql
-- Devices table
CREATE TABLE devices (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    type VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT true
);

-- Telemetry table
CREATE TABLE telemetry (
    id SERIAL PRIMARY KEY,
    device_id INTEGER REFERENCES devices(id) ON DELETE CASCADE,
    value DECIMAL(10,2) NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    metadata JSONB
);

-- Indexes for performance
CREATE INDEX idx_telemetry_device_id ON telemetry(device_id);
CREATE INDEX idx_telemetry_timestamp ON telemetry(timestamp);
CREATE INDEX idx_devices_active ON devices(is_active);
```

#### Data Integrity
- **Foreign Key Constraints**: Ensure referential integrity
- **Check Constraints**: Validate data ranges and formats
- **Unique Constraints**: Prevent duplicate entries
- **Triggers**: Automatic timestamp updates

### MQTT Broker (Eclipse Mosquitto)

#### Topic Structure
```
iot/
├── device/
│   ├── {device_id}/
│   │   ├── telemetry         # Sensor data
│   │   ├── status            # Device health/status
│   │   ├── commands          # Control commands
│   │   └── config            # Configuration updates
│   └── discovery/            # Device discovery
├── system/
│   ├── health                # System health monitoring
│   ├── alerts                # System alerts/notifications
│   └── logs                  # System logging
└── broadcast/
    ├── time                  # Time synchronization
    └── announcements         # System announcements
```

#### Quality of Service (QoS) Levels
- **QoS 0**: At most once delivery (fire and forget)
- **QoS 1**: At least once delivery (acknowledged delivery)
- **QoS 2**: Exactly once delivery (assured delivery)

## 🔄 Data Flow

### Device Registration Flow
```
1. User Input (Frontend) 
   ↓
2. API Request (POST /devices/)
   ↓
3. Data Validation (Pydantic Schema)
   ↓
4. Database Insert (SQLAlchemy)
   ↓
5. Response (Device Object)
   ↓
6. UI Update (React State)
```

### Telemetry Data Flow
```
IoT Device → MQTT Broker → Backend Consumer → Database → WebSocket → Frontend
     ↓              ↓             ↓             ↓           ↓          ↓
  Publish        Topic         Process       Store       Broadcast   Update
  Message      Subscribe      Validate      Data        Event       Charts
```

### Real-time Update Flow
```
1. Telemetry Data Received
   ↓
2. Database Update
   ↓
3. WebSocket Broadcast
   ↓
4. Frontend Event Handler
   ↓
5. Chart Update (Chart.js)
```

## 💾 Database Design

### Entity Relationship Diagram
```
┌─────────────────┐         ┌─────────────────┐
│    Devices      │         │   Telemetry     │
├─────────────────┤         ├─────────────────┤
│ id (PK)         │ 1    ∞  │ id (PK)         │
│ name            │─────────│ device_id (FK)  │
│ type            │         │ value           │
│ created_at      │         │ timestamp       │
│ updated_at      │         │ metadata        │
│ is_active       │         └─────────────────┘
└─────────────────┘
```

### Indexing Strategy
- **Primary Keys**: Clustered indexes for efficient lookups
- **Foreign Keys**: Non-clustered indexes for join operations
- **Timestamp Columns**: B-tree indexes for time-range queries
- **Composite Indexes**: Multi-column indexes for complex queries

### Partitioning Strategy (Future)
- **Time-based Partitioning**: Partition telemetry data by month/year
- **Device-based Partitioning**: Partition by device categories
- **Archive Strategy**: Move old data to separate archive tables

## 🔌 API Design

### RESTful Endpoints

#### Device Management
```http
# List all devices
GET /devices/
Response: [Device]

# Create new device
POST /devices/
Body: DeviceCreate
Response: Device

# Get specific device
GET /devices/{device_id}
Response: Device

# Update device
PUT /devices/{device_id}
Body: DeviceUpdate
Response: Device

# Delete device
DELETE /devices/{device_id}
Response: 204 No Content
```

#### Telemetry Management
```http
# Get device telemetry
GET /devices/{device_id}/telemetry
Query: ?limit=100&offset=0&start_date=2025-01-01&end_date=2025-12-31
Response: [Telemetry]

# Add telemetry data
POST /devices/{device_id}/telemetry
Body: TelemetryCreate
Response: Telemetry

# Get telemetry statistics
GET /devices/{device_id}/telemetry/statistics
Response: TelemetryStats
```

### Error Handling
```json
{
    "detail": [
        {
            "type": "validation_error",
            "loc": ["body", "name"],
            "msg": "Field required",
            "input": {...}
        }
    ]
}
```

### Response Formats
```json
// Success Response
{
    "id": 1,
    "name": "Temperature Sensor",
    "type": "sensor",
    "created_at": "2025-08-04T12:00:00Z",
    "is_active": true
}

// Error Response
{
    "detail": "Device not found",
    "status_code": 404,
    "timestamp": "2025-08-04T12:00:00Z"
}
```

## ⚡ Real-time Communication

### WebSocket Architecture
```python
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.device_subscribers: Dict[int, List[WebSocket]] = {}
    
    async def connect(self, websocket: WebSocket, device_id: int = None):
        await websocket.accept()
        self.active_connections.append(websocket)
        if device_id:
            self.device_subscribers.setdefault(device_id, []).append(websocket)
    
    async def broadcast_to_device_subscribers(self, device_id: int, message: dict):
        if device_id in self.device_subscribers:
            for connection in self.device_subscribers[device_id]:
                await connection.send_json(message)
```

### Message Types
```typescript
interface TelemetryMessage {
    type: 'telemetry_update';
    device_id: number;
    data: {
        value: number;
        timestamp: string;
        metadata?: object;
    };
}

interface DeviceStatusMessage {
    type: 'device_status';
    device_id: number;
    status: 'online' | 'offline' | 'error';
    last_seen: string;
}

interface SystemMessage {
    type: 'system_alert';
    level: 'info' | 'warning' | 'error';
    message: string;
    timestamp: string;
}
```

## 🛡️ Security Architecture

### Authentication & Authorization
- **JWT Tokens**: Stateless authentication (future implementation)
- **Role-Based Access**: User roles and permissions
- **API Key Authentication**: For IoT device authentication

### Data Security
- **Input Validation**: Pydantic schemas for all inputs
- **SQL Injection Prevention**: SQLAlchemy ORM protection
- **XSS Prevention**: Content Security Policy headers
- **CORS Configuration**: Controlled cross-origin requests

### Network Security
- **Container Isolation**: Docker network isolation
- **Reverse Proxy**: Nginx as security layer
- **TLS/SSL**: Encrypted communication (production)
- **Rate Limiting**: Protection against DoS attacks

### MQTT Security
- **Authentication**: Username/password authentication
- **Authorization**: Topic-based access control
- **TLS Encryption**: Secure MQTT communication
- **Client Certificates**: Mutual TLS authentication

## 📈 Scalability Considerations

### Horizontal Scaling
- **Stateless Services**: Easy horizontal scaling
- **Load Balancing**: Nginx load balancer configuration
- **Database Clustering**: PostgreSQL replication
- **MQTT Clustering**: Mosquitto cluster setup

### Vertical Scaling
- **Resource Optimization**: Efficient memory and CPU usage
- **Connection Pooling**: Database connection optimization
- **Caching Strategy**: Redis for caching (future)
- **CDN Integration**: Static asset delivery

### Data Scaling
- **Database Partitioning**: Time-based data partitioning
- **Data Archiving**: Historical data management
- **Compression**: Data compression strategies
- **Analytics Database**: Separate OLAP database

### Monitoring & Observability
- **Metrics Collection**: Prometheus integration
- **Log Aggregation**: Centralized logging
- **Distributed Tracing**: Request tracing
- **Health Checks**: Service health monitoring

## 🔧 Configuration Management

### Environment Variables
```bash
# Database Configuration
DATABASE_HOST=database
DATABASE_PORT=5432
DATABASE_NAME=iot_platform
DATABASE_USER=postgres
DATABASE_PASSWORD=password

# MQTT Configuration
MQTT_BROKER_HOST=mqtt-broker
MQTT_BROKER_PORT=1883
MQTT_USERNAME=
MQTT_PASSWORD=

# Application Configuration
DEBUG=false
LOG_LEVEL=INFO
MAX_CONNECTIONS=1000
CORS_ORIGINS=*

# Security Configuration
SECRET_KEY=your-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Docker Configuration
```yaml
# docker-compose.yml
version: '3.8'
services:
  frontend:
    build: ./frontend
    ports:
      - "3000:80"
    depends_on:
      - backend
    environment:
      - REACT_APP_API_URL=http://localhost:8000

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    depends_on:
      - database
      - mqtt-broker
    environment:
      - DATABASE_URL=postgresql://postgres:password@database:5432/iot_platform
      - MQTT_BROKER_HOST=mqtt-broker
```

## 🔍 Performance Optimization

### Database Optimization
- **Query Optimization**: Efficient SQL queries
- **Index Strategy**: Appropriate indexing
- **Connection Pooling**: Reuse database connections
- **Query Caching**: Cache frequently used queries

### API Optimization
- **Response Caching**: Cache API responses
- **Pagination**: Limit response sizes
- **Compression**: Gzip response compression
- **Async Processing**: Non-blocking operations

### Frontend Optimization
- **Code Splitting**: Lazy loading of components
- **Image Optimization**: Compressed and optimized images
- **Bundle Analysis**: Regular bundle size monitoring
- **Service Workers**: Caching strategies

## 📊 Monitoring & Diagnostics

### Health Checks
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "version": "1.0.0",
        "services": {
            "database": await check_database_health(),
            "mqtt": await check_mqtt_health(),
            "cache": await check_cache_health()
        }
    }
```

### Metrics Collection
- **Application Metrics**: Request rates, response times
- **System Metrics**: CPU, memory, disk usage
- **Business Metrics**: Device counts, data volumes
- **Error Metrics**: Error rates, exception tracking

### Logging Strategy
- **Structured Logging**: JSON format for easy parsing
- **Log Levels**: DEBUG, INFO, WARNING, ERROR, CRITICAL
- **Correlation IDs**: Request tracing across services
- **Log Aggregation**: Centralized log collection

---

This architecture provides a solid foundation for a scalable, maintainable, and performant IoT monitoring platform. The design allows for future enhancements while maintaining clean separation of concerns and following industry best practices.

*Last updated: August 4, 2025*
