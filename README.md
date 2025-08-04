# IoT Monitoring Platform

A comprehensive real-time IoT monitoring platform built with FastAPI, React, PostgreSQL, and MQTT. This platform allows you to manage IoT devices, collect telemetry data, and visualize real-time metrics with interactive charts.

## 🚀 Features

### Backend Features
- **REST API**: Full CRUD operations for devices and telemetry data
- **Real-time Communication**: WebSocket support for live data updates
- **MQTT Integration**: Connect and receive data from IoT devices
- **Database Management**: PostgreSQL with SQLAlchemy ORM
- **Data Validation**: Pydantic schemas for robust data handling
- **Comprehensive Testing**: Full test suite with pytest
- **Extensive Documentation**: Beginner-friendly code comments throughout

### Frontend Features
- **Real-time Dashboard**: Live telemetry visualization with Chart.js
- **Device Management**: Add, view, and manage IoT devices
- **Interactive Charts**: Dynamic charts that update in real-time
- **Responsive Design**: Modern React interface with clean UI
- **WebSocket Integration**: Real-time data streaming from backend

### Infrastructure
- **Containerized**: Complete Docker setup with Docker Compose
- **Scalable Architecture**: Microservices-ready design
- **Production Ready**: Nginx reverse proxy and optimized builds
- **Health Monitoring**: Built-in health checks for all services

## � Screenshots

### Application Dashboard
![IoT Monitoring Platform Dashboard](assets/Screenshot%202025-08-04%20at%2020.32.25.png)

### Device Management Interface
![Device Management](assets/Screenshot%202025-08-04%20at%2020.32.46.png)

## �📋 Prerequisites

Before running this project, make sure you have installed:

- **Docker** (version 20.0 or higher)
- **Docker Compose** (version 1.27 or higher)
- **Git** (for cloning the repository)

## 🛠️ Quick Start

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd IoT-Monitoring-Platform
```

### 2. Start All Services
```bash
# Start the entire platform with one command
docker-compose up -d

# Or start with logs visible (useful for development)
docker-compose up
```

### 3. Verify Services are Running
```bash
# Check status of all services
docker-compose ps

# View logs from specific service
docker-compose logs backend
docker-compose logs frontend
docker-compose logs database
```

### 4. Access the Application

Once all services are running, you can access:

- **Frontend Web Application**: http://localhost:3000
- **Backend API Documentation**: http://localhost:8000/docs
- **Backend Health Check**: http://localhost:8000/ping
- **PostgreSQL Database**: localhost:5432
- **MQTT Broker**: localhost:1883

## 📊 Using the Platform

### Adding Devices

1. Open the web application at http://localhost:3000
2. Navigate to the "Device List" page
3. Click "Add Device" and fill in device information:
   - Device Name (e.g., "Temperature Sensor 1")
   - Device Type (e.g., "temperature_sensor")
   - Location (e.g., "Living Room")

### Viewing Real-time Data

1. Go to the "Live Telemetry" page
2. Select a device from the dropdown
3. Watch real-time charts update as data arrives

### Sending Test Data via API

You can send telemetry data using the REST API:

```bash
# Add a device first
curl -X POST "http://localhost:8000/devices" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Test Sensor",
       "device_type": "temperature",
       "location": "Office"
     }'

# Send telemetry data (replace {device_id} with actual ID)
curl -X POST "http://localhost:8000/devices/{device_id}/telemetry" \
     -H "Content-Type: application/json" \
     -d '{
       "temperature": 23.5,
       "humidity": 65.2,
       "timestamp": "2024-01-01T12:00:00"
     }'
```

### Connecting IoT Devices via MQTT

IoT devices can send data via MQTT to topic: `telemetry/{device_id}`

Example MQTT message format:
```json
{
  "temperature": 25.3,
  "humidity": 60.1,
  "pressure": 1013.25,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

## 🏗️ Architecture

### System Components

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React Frontend │    │  FastAPI Backend │    │   PostgreSQL    │
│   (Port 3000)   │────│   (Port 8000)   │────│   (Port 5432)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                       ┌─────────────────┐
                       │   MQTT Broker   │
                       │   (Port 1883)   │
                       └─────────────────┘
```

### Data Flow

1. **IoT Devices** → MQTT Broker → FastAPI Backend → PostgreSQL
2. **Web Users** → React Frontend → FastAPI Backend → PostgreSQL
3. **Real-time Updates** → FastAPI Backend → WebSocket → React Frontend

## 🔧 Development Setup

### Running Individual Services

For development, you might want to run services individually:

```bash
# Start only the database and MQTT broker
docker-compose up database mqtt-broker -d

# Run backend locally (requires Python 3.9+)
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Run frontend locally (requires Node.js 18+)
cd frontend
npm install
npm run dev
```

### Environment Variables

Create a `.env` file in the project root to customize settings:

```env
# Database Configuration
POSTGRES_DB=iot_platform
POSTGRES_USER=iot_user
POSTGRES_PASSWORD=iot_password

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# MQTT Configuration
MQTT_BROKER_HOST=localhost
MQTT_BROKER_PORT=1883
```

## 🧪 Testing

### Running Backend Tests

```bash
# Run all tests
docker-compose exec backend python -m pytest

# Run tests with coverage
docker-compose exec backend python -m pytest --cov=app tests/

# Run specific test file
docker-compose exec backend python -m pytest tests/test_api.py -v
```

### Manual API Testing

The API documentation is available at http://localhost:8000/docs where you can:
- View all available endpoints
- Test API calls directly in the browser
- See request/response schemas

## 📝 API Documentation

### Device Endpoints

- `GET /devices` - List all devices
- `POST /devices` - Create a new device
- `GET /devices/{device_id}` - Get device details

### Telemetry Endpoints

- `GET /devices/{device_id}/telemetry` - Get device telemetry data
- `POST /devices/{device_id}/telemetry` - Add telemetry data

### WebSocket Endpoints

- `WS /ws` - WebSocket connection for real-time updates

## 🔍 Monitoring and Logs

### Viewing Logs

```bash
# View logs from all services
docker-compose logs -f

# View logs from specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f database
docker-compose logs -f mqtt-broker
```

### Health Checks

All services include health checks:

```bash
# Check backend health
curl http://localhost:8000/ping

# Check all services status
docker-compose ps
```

## 🚨 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Check what's using the port
   lsof -i :3000  # or :8000, :5432, :1883
   
   # Stop the conflicting service or change ports in docker-compose.yml
   ```

2. **Database Connection Error**
   ```bash
   # Restart database service
   docker-compose restart database
   
   # Check database logs
   docker-compose logs database
   ```

3. **MQTT Connection Issues**
   ```bash
   # Check MQTT broker logs
   docker-compose logs mqtt-broker
   
   # Test MQTT connection
   docker-compose exec mqtt-broker mosquitto_pub -h localhost -t test -m "hello"
   ```

4. **Frontend Not Loading**
   ```bash
   # Rebuild frontend
   docker-compose build frontend
   docker-compose up frontend
   ```

### Reset Everything

If you need to start fresh:

```bash
# Stop all services and remove volumes
docker-compose down -v

# Remove all images
docker-compose down --rmi all

# Start fresh
docker-compose up -d
```

## 📚 Documentation

For detailed information about the project, check out our comprehensive documentation:

### 🏗️ Architecture & Design
- **[System Architecture](docs/ARCHITECTURE.md)** - Complete technical architecture guide
- **[Detailed Code Analysis](docs/DETAILED_CODE_ANALYSIS.md)** - Line-by-line code explanation

### 🔌 API & Integration
- **[API Reference](docs/API.md)** - Complete API documentation with examples

### 🚀 Deployment & Operations
- **[Docker Tutorial](docs/DOCKER_TUTORIAL.md)** - Complete Docker guide for beginners
- **[Docker Security](docs/DOCKER_SECURITY.md)** - Security best practices for Docker
- **[Troubleshooting Guide](docs/TROUBLESHOOTING.md)** - Common issues and solutions

### 👨‍💻 Development
- **[Contributing Guide](docs/CONTRIBUTING.md)** - How to contribute to the project

## 🤝 Contributing

This project is designed to be educational and beginner-friendly. All code includes extensive comments explaining:

- What each function does
- Why certain design decisions were made
- How different components interact
- Best practices for IoT platform development

**Getting Started with Contributing:**
1. Read the [Contributing Guide](docs/CONTRIBUTING.md)
2. Check the [Detailed Code Analysis](docs/DETAILED_CODE_ANALYSIS.md) to understand the codebase
3. Review the [API Documentation](docs/API.md) for endpoint details

Feel free to:
- Add new features
- Improve documentation
- Fix bugs
- Add more test cases

## 📄 License

This project is open source and available under the MIT License.

## 🙋‍♂️ Support

For questions or issues:

### 📖 Documentation Resources
1. **[Troubleshooting Guide](docs/TROUBLESHOOTING.md)** - Check common issues and solutions
2. **[API Documentation](docs/API.md)** - Complete API reference at http://localhost:8000/docs
3. **[Architecture Guide](docs/ARCHITECTURE.md)** - Understand system design
4. **[Code Analysis](docs/DETAILED_CODE_ANALYSIS.md)** - Detailed code explanations

### 🛠️ Development Help
- **[Contributing Guide](docs/CONTRIBUTING.md)** - Development workflow and guidelines
- **[Docker Tutorial](docs/DOCKER_TUTORIAL.md)** - Learn Docker from basics
- **[Docker Security](docs/DOCKER_SECURITY.md)** - Security best practices

### 🔍 Quick References
- Review the extensive code comments in the source files
- Check the test files for usage examples
- Use the interactive API documentation at http://localhost:8000/docs

---

**Happy IoT Monitoring!** 🌐📊