# 🤝 Contributing Guide

Welcome to the IoT Monitoring Platform! We're excited that you're interested in contributing. This guide provides everything you need to know to contribute effectively to the project.

## 📋 Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Environment Setup](#development-environment-setup)
4. [Project Structure](#project-structure)
5. [Development Workflow](#development-workflow)
6. [Coding Standards](#coding-standards)
7. [Testing Guidelines](#testing-guidelines)
8. [Documentation](#documentation)
9. [Pull Request Process](#pull-request-process)
10. [Issue Reporting](#issue-reporting)
11. [Feature Requests](#feature-requests)
12. [Release Process](#release-process)
13. [Community & Support](#community--support)

## 📜 Code of Conduct

We are committed to providing a welcoming and inclusive experience for everyone. By participating in this project, you agree to abide by our Code of Conduct:

### Our Standards

**Examples of behavior that contributes to a positive environment:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints and experiences
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Examples of unacceptable behavior:**
- The use of sexualized language or imagery
- Trolling, insulting/derogatory comments, and personal or political attacks
- Public or private harassment
- Publishing others' private information without explicit permission
- Other conduct which could reasonably be considered inappropriate in a professional setting

### Enforcement

Project maintainers are responsible for clarifying standards of acceptable behavior and will take appropriate corrective action in response to any instances of unacceptable behavior.

**Contact:** For questions about the Code of Conduct, email: conduct@iot-platform.org

## 🚀 Getting Started

### Prerequisites

Before contributing, ensure you have:

#### Required Software
- **Git**: Version control system
- **Docker**: For containerized development (recommended)
- **Docker Compose**: For orchestrating multi-container applications
- **Node.js**: v18+ for frontend development
- **Python**: v3.9+ for backend development
- **PostgreSQL**: v13+ for database development (if not using Docker)

#### Recommended Tools
- **VS Code**: With recommended extensions
- **Git GUI**: GitKraken, SourceTree, or VS Code Git integration
- **API Testing**: Postman, Insomnia, or Thunder Client
- **Database Tool**: pgAdmin, DBeaver, or VS Code PostgreSQL extension

### First Contribution Checklist

- [ ] Read this contributing guide completely
- [ ] Set up development environment
- [ ] Join our communication channels
- [ ] Look for `good-first-issue` labels
- [ ] Introduce yourself to the community

### Quick Setup for Immediate Contribution

```bash
# 1. Fork the repository on GitHub
# 2. Clone your fork
git clone https://github.com/YOUR_USERNAME/iot-monitoring-platform.git
cd iot-monitoring-platform

# 3. Add upstream remote
git remote add upstream https://github.com/original-org/iot-monitoring-platform.git

# 4. Set up development environment
./scripts/setup_dev.sh

# 5. Verify everything works
docker-compose up -d
curl http://localhost:8000/health

# 6. Create a new branch for your contribution
git checkout -b feature/your-feature-name
```

## 🛠️ Development Environment Setup

### Option 1: Docker Development (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/your-org/iot-monitoring-platform.git
cd iot-monitoring-platform

# 2. Create development environment file
cp backend/configure.env.example backend/configure.env

# 3. Start development services
docker-compose -f docker-compose.dev.yml up -d

# 4. Install development dependencies
docker-compose exec backend pip install -r requirements.dev.txt
docker-compose exec frontend npm install

# 5. Set up pre-commit hooks
docker-compose exec backend pre-commit install
```

### Option 2: Local Development

#### Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements.dev.txt

# Set up environment variables
cp configure.env.example configure.env
# Edit configure.env with your settings

# Start PostgreSQL (if not using Docker)
# Option A: Local PostgreSQL
createdb iot_monitoring
psql iot_monitoring < scripts/init_db.sql

# Option B: Docker PostgreSQL only
docker run --name dev-postgres -p 5432:5432 \
  -e POSTGRES_DB=iot_monitoring \
  -e POSTGRES_USER=iot_user \
  -e POSTGRES_PASSWORD=iot_password \
  -d postgres:13

# Run database migrations
alembic upgrade head

# Start development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev

# Or for production build testing
npm run build
npm run preview
```

### VS Code Development Setup

#### Recommended Extensions
Create `.vscode/extensions.json`:
```json
{
  "recommendations": [
    "ms-python.python",
    "ms-python.black-formatter",
    "ms-python.flake8",
    "ms-python.mypy-type-checker",
    "bradlc.vscode-tailwindcss",
    "esbenp.prettier-vscode",
    "ms-vscode.vscode-json",
    "ms-vscode-remote.remote-containers",
    "ms-azuretools.vscode-docker",
    "ckolkman.vscode-postgres"
  ]
}
```

#### Development Container
Create `.devcontainer/devcontainer.json`:
```json
{
  "name": "IoT Platform Dev",
  "dockerComposeFile": "../docker-compose.dev.yml",
  "service": "backend",
  "workspaceFolder": "/workspace",
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.black-formatter",
        "ms-python.flake8"
      ]
    }
  },
  "postCreateCommand": "pip install -r requirements.dev.txt && pre-commit install",
  "remoteUser": "vscode"
}
```

## 📁 Project Structure

Understanding the project structure is crucial for effective contribution:

```
iot-monitoring-platform/
├── 📁 backend/                 # FastAPI backend application
│   ├── 📁 app/                 # Main application package
│   │   ├── 📄 main.py          # FastAPI application entry point
│   │   ├── 📄 models.py        # SQLAlchemy database models
│   │   ├── 📄 schemas.py       # Pydantic request/response schemas
│   │   ├── 📄 database.py      # Database configuration
│   │   ├── 📄 crud.py          # Database operations
│   │   ├── 📄 mqtt_service.py  # MQTT client service
│   │   ├── 📄 websocket.py     # WebSocket connection manager
│   │   └── 📁 routes/          # API route modules
│   │       ├── 📄 devices.py   # Device management endpoints
│   │       └── 📄 telemetry.py # Telemetry data endpoints
│   ├── 📁 tests/               # Backend test suite
│   ├── 📄 requirements.txt     # Python dependencies
│   ├── 📄 requirements.dev.txt # Development dependencies
│   └── 📄 Dockerfile           # Backend container definition
├── 📁 frontend/                # React frontend application
│   ├── 📁 src/                 # Source code
│   │   ├── 📄 main.jsx         # Application entry point
│   │   ├── 📄 App.jsx          # Main App component
│   │   ├── 📁 components/      # Reusable UI components
│   │   ├── 📁 pages/           # Page components
│   │   │   ├── 📄 DeviceList.jsx    # Device management page
│   │   │   └── 📄 LiveTelemetry.jsx # Real-time data visualization
│   │   └── 📁 services/        # API communication services
│   │       └── 📄 api.js       # API client configuration
│   ├── 📄 package.json         # Node.js dependencies
│   ├── 📄 vite.config.js       # Vite build configuration
│   └── 📄 Dockerfile           # Frontend container definition
├── 📁 docs/                    # Documentation
├── 📁 scripts/                 # Utility scripts
├── 📁 tests/                   # Integration tests
├── 📄 docker-compose.yml       # Production compose file
├── 📄 docker-compose.dev.yml   # Development compose file
└── 📄 README.md                # Project overview
```

### Component Responsibilities

#### Backend (`/backend`)
- **FastAPI REST API**: Handles HTTP requests and responses
- **Database Models**: SQLAlchemy ORM models for data persistence
- **MQTT Integration**: Connects to MQTT broker for IoT device communication
- **WebSocket Service**: Provides real-time data streaming
- **Authentication**: User management and API security

#### Frontend (`/frontend`)
- **React Application**: User interface built with React 18
- **Real-time Charts**: Data visualization using Chart.js
- **Device Management**: UI for managing IoT devices
- **Live Dashboard**: Real-time telemetry data display
- **Responsive Design**: Mobile-friendly interface

#### Infrastructure
- **Docker Containers**: Containerized services for easy deployment
- **PostgreSQL Database**: Persistent data storage
- **MQTT Broker**: Message queuing for IoT devices
- **Nginx**: Web server and reverse proxy

## 🔄 Development Workflow

### Git Workflow

We follow the **GitFlow** branching model with some modifications:

#### Branch Types
- **`main`**: Production-ready code
- **`develop`**: Integration branch for features
- **`feature/*`**: New features and enhancements
- **`bugfix/*`**: Bug fixes for development
- **`hotfix/*`**: Critical fixes for production
- **`release/*`**: Release preparation

#### Workflow Steps

1. **Start New Work**
```bash
# Sync with upstream
git checkout develop
git pull upstream develop

# Create feature branch
git checkout -b feature/add-device-alerts

# Or for bug fixes
git checkout -b bugfix/fix-websocket-connection
```

2. **Development Process**
```bash
# Make changes and commit regularly
git add .
git commit -m "feat: add device alert system

- Implement alert threshold configuration
- Add email notification service
- Update device model with alert settings"

# Push to your fork regularly
git push origin feature/add-device-alerts
```

3. **Keep Branch Updated**
```bash
# Regularly sync with upstream
git fetch upstream
git checkout develop
git pull upstream develop
git checkout feature/add-device-alerts
git rebase develop
```

4. **Prepare for Review**
```bash
# Ensure tests pass
npm test                    # Frontend tests
pytest                     # Backend tests
docker-compose -f docker-compose.test.yml up --abort-on-container-exit

# Check code quality
npm run lint               # Frontend linting
flake8 backend/           # Backend linting
black backend/            # Code formatting

# Update documentation if needed
```

### Commit Message Convention

We follow the **Conventional Commits** specification:

#### Format
```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

#### Types
- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, etc.)
- **refactor**: Code refactoring
- **test**: Adding or modifying tests
- **chore**: Maintenance tasks

#### Examples
```bash
feat(api): add device status monitoring endpoint

Implement new endpoint for real-time device status tracking.
Includes WebSocket notifications for status changes.

Closes #123

fix(frontend): resolve chart rendering issue on mobile devices

The telemetry charts were not properly responsive on mobile.
Updated Chart.js configuration for better mobile support.

Fixes #456

docs(api): update authentication documentation

Added examples for JWT token usage and refresh flow.
Clarified rate limiting policies.

test(backend): add integration tests for MQTT service

Comprehensive test coverage for MQTT message processing
and error handling scenarios.
```

## 📝 Coding Standards

### Python Backend Standards

#### Code Style
We use **Black** for code formatting and **flake8** for linting.

```python
# Good: Follow PEP 8 and Black formatting
from typing import List, Optional
from datetime import datetime

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Device
from app.schemas import DeviceCreate, DeviceResponse


async def create_device(
    device_data: DeviceCreate,
    db: Session = Depends(get_db)
) -> DeviceResponse:
    """Create a new IoT device.
    
    Args:
        device_data: Device creation data
        db: Database session
        
    Returns:
        Created device information
        
    Raises:
        HTTPException: If device name already exists
    """
    existing_device = db.query(Device).filter(
        Device.name == device_data.name
    ).first()
    
    if existing_device:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Device with this name already exists"
        )
    
    device = Device(**device_data.dict())
    db.add(device)
    db.commit()
    db.refresh(device)
    
    return DeviceResponse.from_orm(device)
```

#### Configuration Files

**setup.cfg**
```ini
[flake8]
max-line-length = 88
exclude = __pycache__,migrations
ignore = E203, W503

[mypy]
python_version = 3.9
warn_return_any = True
warn_unused_configs = True
disallow_untyped_defs = True

[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short --strict-markers
```

**pyproject.toml**
```toml
[tool.black]
line-length = 88
target-version = ['py39']
include = '\.pyi?$'
extend-exclude = '''
/(
  migrations
)/
'''

[tool.isort]
profile = "black"
multi_line_output = 3
line_length = 88
```

#### Type Hints
```python
from typing import List, Optional, Dict, Any, Union
from datetime import datetime

# Always use type hints for function parameters and return values
def process_telemetry_data(
    device_id: int,
    data: Dict[str, Any],
    timestamp: Optional[datetime] = None
) -> List[TelemetryPoint]:
    """Process raw telemetry data into structured format."""
    pass

# Use Union for multiple types
def get_device_value(device_id: int) -> Union[float, str, None]:
    """Get the latest value from a device."""
    pass

# Use generic types for containers
def get_devices_by_type(device_type: str) -> List[Device]:
    """Get all devices of a specific type."""
    pass
```

#### Error Handling
```python
from fastapi import HTTPException, status
import logging

logger = logging.getLogger(__name__)

async def get_device(device_id: int, db: Session) -> Device:
    """Get device by ID with proper error handling."""
    try:
        device = db.query(Device).filter(Device.id == device_id).first()
        
        if not device:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Device with ID {device_id} not found"
            )
        
        return device
        
    except SQLAlchemyError as e:
        logger.error(f"Database error getting device {device_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error occurred"
        )
    except Exception as e:
        logger.error(f"Unexpected error getting device {device_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )
```

### Frontend JavaScript/React Standards

#### Code Style
We use **Prettier** for formatting and **ESLint** for linting.

**.eslintrc.js**
```javascript
module.exports = {
  env: {
    browser: true,
    es2021: true,
    node: true,
  },
  extends: [
    'eslint:recommended',
    '@typescript-eslint/recommended',
    'plugin:react/recommended',
    'plugin:react-hooks/recommended',
    'prettier',
  ],
  parser: '@typescript-eslint/parser',
  parserOptions: {
    ecmaFeatures: {
      jsx: true,
    },
    ecmaVersion: 12,
    sourceType: 'module',
  },
  plugins: ['react', '@typescript-eslint'],
  rules: {
    'react/react-in-jsx-scope': 'off',
    '@typescript-eslint/no-unused-vars': 'error',
    'react-hooks/exhaustive-deps': 'warn',
  },
  settings: {
    react: {
      version: 'detect',
    },
  },
};
```

**.prettierrc**
```json
{
  "semi": true,
  "trailingComma": "es5",
  "singleQuote": true,
  "printWidth": 80,
  "tabWidth": 2,
  "useTabs": false
}
```

#### React Component Standards
```jsx
import React, { useState, useEffect, useCallback } from 'react';
import PropTypes from 'prop-types';

/**
 * DeviceCard component displays device information and status.
 * 
 * @param {Object} props - Component props
 * @param {Object} props.device - Device data object
 * @param {Function} props.onUpdate - Callback for device updates
 * @param {boolean} props.isLoading - Loading state indicator
 */
const DeviceCard = ({ device, onUpdate, isLoading = false }) => {
  const [isExpanded, setIsExpanded] = useState(false);
  const [telemetryData, setTelemetryData] = useState([]);

  // Use useCallback for event handlers to prevent unnecessary re-renders
  const handleExpand = useCallback(() => {
    setIsExpanded(prev => !prev);
  }, []);

  // Use useEffect for side effects
  useEffect(() => {
    if (isExpanded && device?.id) {
      fetchTelemetryData(device.id);
    }
  }, [isExpanded, device?.id]);

  const fetchTelemetryData = async (deviceId) => {
    try {
      const response = await api.get(`/devices/${deviceId}/telemetry`);
      setTelemetryData(response.data);
    } catch (error) {
      console.error('Failed to fetch telemetry data:', error);
      // Handle error appropriately
    }
  };

  if (isLoading) {
    return <DeviceCardSkeleton />;
  }

  return (
    <div className="device-card" data-testid="device-card">
      <div className="device-header" onClick={handleExpand}>
        <h3>{device.name}</h3>
        <span className={`status ${device.isActive ? 'active' : 'inactive'}`}>
          {device.isActive ? 'Online' : 'Offline'}
        </span>
      </div>
      
      {isExpanded && (
        <div className="device-details">
          <p>Type: {device.type}</p>
          <p>Last seen: {device.lastSeen}</p>
          {telemetryData.length > 0 && (
            <TelemetryChart data={telemetryData} />
          )}
        </div>
      )}
    </div>
  );
};

DeviceCard.propTypes = {
  device: PropTypes.shape({
    id: PropTypes.number.isRequired,
    name: PropTypes.string.isRequired,
    type: PropTypes.string.isRequired,
    isActive: PropTypes.bool.isRequired,
    lastSeen: PropTypes.string,
  }).isRequired,
  onUpdate: PropTypes.func.isRequired,
  isLoading: PropTypes.bool,
};

export default DeviceCard;
```

#### API Service Standards
```javascript
// services/api.js
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || '/api';

// Create axios instance with common configuration
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for adding auth tokens
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized access
      localStorage.removeItem('authToken');
      window.location.href = '/login';
    }
    
    // Log error for monitoring
    console.error('API Error:', {
      url: error.config?.url,
      method: error.config?.method,
      status: error.response?.status,
      message: error.response?.data?.detail || error.message,
    });
    
    return Promise.reject(error);
  }
);

// Device API methods
export const deviceAPI = {
  getAll: () => api.get('/devices'),
  getById: (id) => api.get(`/devices/${id}`),
  create: (data) => api.post('/devices', data),
  update: (id, data) => api.put(`/devices/${id}`, data),
  delete: (id) => api.delete(`/devices/${id}`),
};

// Telemetry API methods
export const telemetryAPI = {
  getForDevice: (deviceId, params = {}) => 
    api.get(`/devices/${deviceId}/telemetry`, { params }),
  addReading: (deviceId, data) => 
    api.post(`/devices/${deviceId}/telemetry`, data),
  getStatistics: (deviceId, params = {}) => 
    api.get(`/devices/${deviceId}/telemetry/statistics`, { params }),
};

export default api;
```

### Database Standards

#### Migration Files
```python
"""Add device alerts table

Revision ID: 001_add_device_alerts
Revises: 000_initial
Create Date: 2025-08-04 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers
revision = '001_add_device_alerts'
down_revision = '000_initial'
branch_labels = None
depends_on = None


def upgrade():
    """Add device alerts functionality."""
    # Create alerts table
    op.create_table(
        'device_alerts',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('device_id', sa.Integer(), nullable=False),
        sa.Column('alert_type', sa.String(50), nullable=False),
        sa.Column('threshold_value', sa.Float(), nullable=True),
        sa.Column('comparison_operator', sa.String(10), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('created_at', sa.DateTime(timezone=True), 
                 server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), 
                 server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['device_id'], ['devices.id'], 
                               ondelete='CASCADE'),
    )
    
    # Create indexes
    op.create_index('idx_device_alerts_device_id', 'device_alerts', ['device_id'])
    op.create_index('idx_device_alerts_active', 'device_alerts', ['is_active'])


def downgrade():
    """Remove device alerts functionality."""
    op.drop_index('idx_device_alerts_active', table_name='device_alerts')
    op.drop_index('idx_device_alerts_device_id', table_name='device_alerts')
    op.drop_table('device_alerts')
```

## 🧪 Testing Guidelines

### Backend Testing

#### Test Structure
```python
# tests/test_devices.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import get_db, Base
from app.models import Device

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    """Override database dependency for testing."""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def db():
    """Create test database tables."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)

@pytest.fixture
def sample_device():
    """Create sample device data."""
    return {
        "name": "Test Temperature Sensor",
        "type": "Temperature",
        "location": "Test Lab"
    }

class TestDeviceAPI:
    """Test device API endpoints."""
    
    def test_create_device_success(self, client, db, sample_device):
        """Test successful device creation."""
        response = client.post("/devices/", json=sample_device)
        
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == sample_device["name"]
        assert data["type"] == sample_device["type"]
        assert "id" in data
        assert "created_at" in data

    def test_create_device_duplicate_name(self, client, db, sample_device):
        """Test device creation with duplicate name."""
        # Create first device
        client.post("/devices/", json=sample_device)
        
        # Try to create duplicate
        response = client.post("/devices/", json=sample_device)
        
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"]

    def test_get_device_success(self, client, db, sample_device):
        """Test successful device retrieval."""
        # Create device
        create_response = client.post("/devices/", json=sample_device)
        device_id = create_response.json()["id"]
        
        # Get device
        response = client.get(f"/devices/{device_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == device_id
        assert data["name"] == sample_device["name"]

    def test_get_device_not_found(self, client, db):
        """Test device retrieval with invalid ID."""
        response = client.get("/devices/999")
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"]

    @pytest.mark.parametrize("invalid_data,expected_field", [
        ({"type": "Temperature"}, "name"),  # Missing name
        ({"name": "Test Device"}, "type"),  # Missing type
        ({"name": "", "type": "Temperature"}, "name"),  # Empty name
    ])
    def test_create_device_validation_errors(self, client, db, invalid_data, expected_field):
        """Test device creation validation."""
        response = client.post("/devices/", json=invalid_data)
        
        assert response.status_code == 422
        errors = response.json()["detail"]
        assert any(error["loc"][-1] == expected_field for error in errors)
```

#### Integration Tests
```python
# tests/test_integration.py
import pytest
import asyncio
from unittest.mock import AsyncMock, patch

from app.mqtt_service import MQTTService
from app.websocket import ConnectionManager

class TestMQTTIntegration:
    """Test MQTT service integration."""
    
    @pytest.mark.asyncio
    async def test_mqtt_message_processing(self):
        """Test MQTT message processing workflow."""
        # Mock dependencies
        mock_db = AsyncMock()
        mock_websocket_manager = AsyncMock()
        
        mqtt_service = MQTTService(
            db=mock_db,
            websocket_manager=mock_websocket_manager
        )
        
        # Simulate MQTT message
        test_message = {
            "device_id": 1,
            "value": 23.5,
            "timestamp": "2025-08-04T12:00:00Z"
        }
        
        with patch.object(mqtt_service, 'process_telemetry_message') as mock_process:
            await mqtt_service.on_message("devices/1/telemetry", str(test_message))
            
            mock_process.assert_called_once()
            mock_websocket_manager.broadcast.assert_called_once()

class TestWebSocketIntegration:
    """Test WebSocket real-time functionality."""
    
    @pytest.mark.asyncio
    async def test_websocket_telemetry_broadcast(self):
        """Test telemetry data broadcasting via WebSocket."""
        connection_manager = ConnectionManager()
        
        # Mock WebSocket connections
        mock_websocket1 = AsyncMock()
        mock_websocket2 = AsyncMock()
        
        await connection_manager.connect(mock_websocket1)
        await connection_manager.connect(mock_websocket2)
        
        # Broadcast telemetry data
        telemetry_data = {
            "device_id": 1,
            "value": 25.0,
            "timestamp": "2025-08-04T12:00:00Z"
        }
        
        await connection_manager.broadcast_telemetry(telemetry_data)
        
        # Verify both connections received the data
        mock_websocket1.send_json.assert_called_once_with({
            "type": "telemetry_update",
            "data": telemetry_data
        })
        mock_websocket2.send_json.assert_called_once_with({
            "type": "telemetry_update",
            "data": telemetry_data
        })
```

#### Performance Tests
```python
# tests/test_performance.py
import pytest
import time
from concurrent.futures import ThreadPoolExecutor
from fastapi.testclient import TestClient

from app.main import app

class TestAPIPerformance:
    """Test API performance under load."""
    
    def test_device_list_performance(self, client):
        """Test device list endpoint performance."""
        # Create test devices
        for i in range(100):
            client.post("/devices/", json={
                "name": f"Device {i}",
                "type": "Temperature"
            })
        
        # Measure response time
        start_time = time.time()
        response = client.get("/devices/")
        end_time = time.time()
        
        assert response.status_code == 200
        assert len(response.json()) == 100
        assert (end_time - start_time) < 1.0  # Should respond within 1 second

    def test_concurrent_requests(self, client):
        """Test API under concurrent load."""
        def make_request():
            return client.get("/health")
        
        # Execute 50 concurrent requests
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request) for _ in range(50)]
            responses = [future.result() for future in futures]
        
        # All requests should succeed
        assert all(response.status_code == 200 for response in responses)
```

### Frontend Testing

#### Component Tests
```jsx
// src/components/__tests__/DeviceCard.test.jsx
import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import { act } from 'react-dom/test-utils';

import DeviceCard from '../DeviceCard';
import * as api from '../../services/api';

// Mock API service
jest.mock('../../services/api');

const mockDevice = {
  id: 1,
  name: 'Test Temperature Sensor',
  type: 'Temperature',
  isActive: true,
  lastSeen: '2025-08-04T12:00:00Z',
};

describe('DeviceCard', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders device information correctly', () => {
    render(
      <DeviceCard 
        device={mockDevice} 
        onUpdate={jest.fn()} 
        isLoading={false} 
      />
    );

    expect(screen.getByText('Test Temperature Sensor')).toBeInTheDocument();
    expect(screen.getByText('Online')).toBeInTheDocument();
    expect(screen.getByTestId('device-card')).toBeInTheDocument();
  });

  test('shows loading state when isLoading is true', () => {
    render(
      <DeviceCard 
        device={mockDevice} 
        onUpdate={jest.fn()} 
        isLoading={true} 
      />
    );

    expect(screen.getByTestId('device-card-skeleton')).toBeInTheDocument();
  });

  test('expands to show device details when clicked', async () => {
    const mockTelemetryData = [
      { id: 1, value: 23.5, timestamp: '2025-08-04T12:00:00Z' },
      { id: 2, value: 24.0, timestamp: '2025-08-04T12:01:00Z' },
    ];

    api.get.mockResolvedValue({ data: mockTelemetryData });

    render(
      <DeviceCard 
        device={mockDevice} 
        onUpdate={jest.fn()} 
        isLoading={false} 
      />
    );

    // Click to expand
    const header = screen.getByRole('button', { name: /expand device/i });
    fireEvent.click(header);

    // Wait for details to load
    await waitFor(() => {
      expect(screen.getByText('Type: Temperature')).toBeInTheDocument();
    });

    expect(api.get).toHaveBeenCalledWith('/devices/1/telemetry');
  });

  test('handles API error gracefully', async () => {
    const consoleSpy = jest.spyOn(console, 'error').mockImplementation();
    api.get.mockRejectedValue(new Error('API Error'));

    render(
      <DeviceCard 
        device={mockDevice} 
        onUpdate={jest.fn()} 
        isLoading={false} 
      />
    );

    // Click to expand
    const header = screen.getByRole('button', { name: /expand device/i });
    fireEvent.click(header);

    await waitFor(() => {
      expect(consoleSpy).toHaveBeenCalledWith(
        'Failed to fetch telemetry data:',
        expect.any(Error)
      );
    });

    consoleSpy.mockRestore();
  });

  test('calls onUpdate when device is updated', () => {
    const mockOnUpdate = jest.fn();

    render(
      <DeviceCard 
        device={mockDevice} 
        onUpdate={mockOnUpdate} 
        isLoading={false} 
      />
    );

    // Trigger update action (if implemented)
    const updateButton = screen.getByRole('button', { name: /update/i });
    fireEvent.click(updateButton);

    expect(mockOnUpdate).toHaveBeenCalledWith(mockDevice.id);
  });
});
```

#### E2E Tests
```jsx
// cypress/e2e/device-management.cy.js
describe('Device Management', () => {
  beforeEach(() => {
    // Reset database state
    cy.task('db:seed');
    cy.visit('/');
  });

  it('should display device list', () => {
    cy.get('[data-testid="device-list"]').should('be.visible');
    cy.get('[data-testid="device-card"]').should('have.length.at.least', 1);
  });

  it('should create a new device', () => {
    // Open create device modal
    cy.get('[data-testid="add-device-button"]').click();
    
    // Fill form
    cy.get('[data-testid="device-name-input"]').type('Test Device');
    cy.get('[data-testid="device-type-select"]').select('Temperature');
    cy.get('[data-testid="device-location-input"]').type('Test Location');
    
    // Submit form
    cy.get('[data-testid="submit-button"]').click();
    
    // Verify device was created
    cy.get('[data-testid="device-card"]').should('contain', 'Test Device');
    cy.get('[data-testid="success-message"]').should('be.visible');
  });

  it('should show real-time telemetry data', () => {
    // Click on device to view details
    cy.get('[data-testid="device-card"]').first().click();
    
    // Wait for telemetry chart to load
    cy.get('[data-testid="telemetry-chart"]').should('be.visible');
    
    // Simulate new telemetry data via WebSocket
    cy.window().its('websocket').then((ws) => {
      ws.send(JSON.stringify({
        type: 'telemetry_update',
        device_id: 1,
        data: { value: 25.5, timestamp: new Date().toISOString() }
      }));
    });
    
    // Verify chart updates
    cy.get('[data-testid="telemetry-chart"]').should('contain', '25.5');
  });

  it('should handle API errors gracefully', () => {
    // Intercept API call and return error
    cy.intercept('GET', '/api/devices', { statusCode: 500 }).as('getDevicesError');
    
    cy.visit('/');
    cy.wait('@getDevicesError');
    
    // Verify error message is displayed
    cy.get('[data-testid="error-message"]').should('be.visible');
    cy.get('[data-testid="retry-button"]').should('be.visible');
  });
});
```

### Test Configuration

#### pytest.ini
```ini
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    -v
    --tb=short
    --strict-markers
    --cov=app
    --cov-report=html
    --cov-report=term-missing
    --cov-fail-under=80
markers =
    slow: marks tests as slow (deselect with '-m "not slow"')
    integration: marks tests as integration tests
    unit: marks tests as unit tests
filterwarnings =
    ignore::UserWarning
    ignore::DeprecationWarning
```

#### Jest Configuration (package.json)
```json
{
  "scripts": {
    "test": "jest",
    "test:watch": "jest --watch",
    "test:coverage": "jest --coverage",
    "test:e2e": "cypress run"
  },
  "jest": {
    "testEnvironment": "jsdom",
    "setupFilesAfterEnv": ["<rootDir>/src/setupTests.js"],
    "moduleNameMapping": {
      "\\.(css|less|scss|sass)$": "identity-obj-proxy"
    },
    "collectCoverageFrom": [
      "src/**/*.{js,jsx}",
      "!src/index.js",
      "!src/setupTests.js"
    ],
    "coverageThreshold": {
      "global": {
        "branches": 70,
        "functions": 70,
        "lines": 70,
        "statements": 70
      }
    }
  }
}
```

## 📚 Documentation

### Code Documentation

#### Python Docstrings
Follow **Google Style** docstrings:

```python
def calculate_device_statistics(
    device_id: int,
    start_date: datetime,
    end_date: datetime,
    db: Session
) -> Dict[str, float]:
    """Calculate statistical metrics for device telemetry data.

    This function computes various statistical measures including mean,
    median, standard deviation, and percentiles for telemetry data
    within the specified date range.

    Args:
        device_id: Unique identifier for the device
        start_date: Start of the analysis period (inclusive)
        end_date: End of the analysis period (inclusive)
        db: Database session for executing queries

    Returns:
        Dictionary containing statistical metrics:
        - mean: Average value
        - median: Median value
        - std_dev: Standard deviation
        - min_value: Minimum value
        - max_value: Maximum value
        - percentile_25: 25th percentile
        - percentile_75: 75th percentile
        - count: Total number of data points

    Raises:
        ValueError: If start_date is after end_date
        HTTPException: If device not found or database error occurs

    Example:
        >>> stats = calculate_device_statistics(
        ...     device_id=1,
        ...     start_date=datetime(2025, 8, 1),
        ...     end_date=datetime(2025, 8, 4),
        ...     db=db_session
        ... )
        >>> print(stats['mean'])
        23.45
    """
    if start_date > end_date:
        raise ValueError("start_date must be before or equal to end_date")
    
    # Implementation here...
```

#### JSDoc Comments
```javascript
/**
 * Fetches real-time telemetry data for a specific device
 * @param {number} deviceId - The unique identifier of the device
 * @param {Object} options - Configuration options
 * @param {number} [options.limit=100] - Maximum number of records to fetch
 * @param {string} [options.timeRange='1h'] - Time range for data (1h, 6h, 24h, 7d)
 * @param {boolean} [options.realTime=true] - Whether to establish WebSocket connection
 * @returns {Promise<Object>} Promise resolving to telemetry data and WebSocket connection
 * @throws {Error} When device ID is invalid or API request fails
 * 
 * @example
 * // Fetch recent telemetry data with real-time updates
 * const { data, websocket } = await fetchDeviceTelemetry(1, {
 *   limit: 50,
 *   timeRange: '6h',
 *   realTime: true
 * });
 * 
 * // Listen for real-time updates
 * websocket.onmessage = (event) => {
 *   const update = JSON.parse(event.data);
 *   updateChart(update.data);
 * };
 */
async function fetchDeviceTelemetry(deviceId, options = {}) {
  const {
    limit = 100,
    timeRange = '1h',
    realTime = true
  } = options;

  // Validate input
  if (!deviceId || typeof deviceId !== 'number') {
    throw new Error('Device ID must be a valid number');
  }

  // Implementation here...
}
```

### API Documentation

Keep OpenAPI/Swagger documentation current:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI(
    title="IoT Monitoring Platform API",
    description="REST API for managing IoT devices and telemetry data",
    version="1.0.0",
    contact={
        "name": "IoT Platform Team",
        "email": "team@iot-platform.org",
        "url": "https://github.com/your-org/iot-monitoring-platform"
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT"
    }
)

class DeviceCreate(BaseModel):
    """Schema for creating a new device."""
    
    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Human-readable device name",
        example="Living Room Temperature Sensor"
    )
    type: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Device type or category",
        example="Temperature Sensor"
    )
    location: Optional[str] = Field(
        None,
        max_length=200,
        description="Physical location of the device",
        example="Living Room"
    )
    metadata: Optional[dict] = Field(
        None,
        description="Additional device metadata",
        example={"manufacturer": "SensorCorp", "model": "TC-100"}
    )

@app.post(
    "/devices/",
    response_model=DeviceResponse,
    status_code=201,
    summary="Create a new IoT device",
    description="Register a new IoT device in the system",
    response_description="Successfully created device information",
    tags=["devices"]
)
async def create_device(device: DeviceCreate, db: Session = Depends(get_db)):
    """Create a new IoT device in the system."""
    # Implementation here...
```

### README Updates

Keep README.md current with:

- **Quick start instructions**
- **Feature highlights**
- **Installation requirements**
- **Configuration options**
- **Contributing guidelines link**
- **License information**
- **Contact information**

## 🔄 Pull Request Process

### Before Submitting

1. **Ensure all tests pass**
```bash
# Backend tests
pytest
pytest --cov=app --cov-report=html

# Frontend tests
npm test
npm run test:coverage

# Integration tests
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

2. **Check code quality**
```bash
# Python formatting and linting
black backend/
flake8 backend/
mypy backend/

# JavaScript formatting and linting
npm run lint
npm run format

# Check for security issues
bandit -r backend/
npm audit
```

3. **Update documentation**
- Update docstrings and comments
- Update README if needed
- Update API documentation
- Add/update tests

### Pull Request Template

When creating a pull request, use this template:

```markdown
## Description
Brief description of changes made and problem solved.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Code refactoring

## Related Issues
Closes #[issue_number]
Fixes #[issue_number]
Addresses #[issue_number]

## Changes Made
### Backend
- [ ] Added new API endpoint for device alerts
- [ ] Updated database models
- [ ] Added validation for alert thresholds

### Frontend
- [ ] Created alert configuration UI
- [ ] Added real-time alert notifications
- [ ] Updated device management page

### Infrastructure
- [ ] Updated Docker configuration
- [ ] Added environment variables
- [ ] Updated documentation

## Testing
- [ ] All existing tests pass
- [ ] Added new tests for new functionality
- [ ] Integration tests pass
- [ ] Manual testing completed

## Screenshots (if applicable)
![Description](url-to-screenshot)

## Checklist
- [ ] My code follows the project's style guidelines
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes
- [ ] Any dependent changes have been merged and published

## Additional Notes
Any additional information, concerns, or questions for reviewers.
```

### Review Process

1. **Automated Checks**
   - CI/CD pipeline runs all tests
   - Code quality checks (linting, formatting)
   - Security scans
   - Documentation builds

2. **Peer Review**
   - At least 2 reviewers required
   - Focus on code quality, logic, and maintainability
   - Check for security issues
   - Verify documentation is adequate

3. **Final Review**
   - Maintainer review for architectural decisions
   - Performance impact assessment
   - Breaking change evaluation

### Addressing Review Comments

```bash
# Make requested changes
git add .
git commit -m "address review comments: fix validation logic"

# Push updates
git push origin feature/add-device-alerts

# If squashing commits is requested
git rebase -i HEAD~3  # For last 3 commits
# Follow interactive rebase instructions
git push --force-with-lease origin feature/add-device-alerts
```

## 🐛 Issue Reporting

### Bug Report Template

```markdown
**Bug Description**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected Behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
- OS: [e.g. Ubuntu 20.04]
- Browser: [e.g. Chrome 96]
- Docker version: [e.g. 20.10.8]
- Node.js version: [e.g. 18.12.0]
- Python version: [e.g. 3.9.7]

**Container Logs**
```
Include relevant logs from docker-compose logs
```

**Additional Context**
Add any other context about the problem here.

**Possible Solution**
If you have ideas about what might be causing the issue or how to fix it.
```

### Security Issues

**DO NOT** open public issues for security vulnerabilities. Instead:

1. Email security@iot-platform.org
2. Include detailed description
3. Provide steps to reproduce
4. Allow 90 days for fix before public disclosure

## 💡 Feature Requests

### Feature Request Template

```markdown
**Is your feature request related to a problem? Please describe.**
A clear and concise description of what the problem is. Ex. I'm always frustrated when [...]

**Describe the solution you'd like**
A clear and concise description of what you want to happen.

**Describe alternatives you've considered**
A clear and concise description of any alternative solutions or features you've considered.

**Use Cases**
Describe specific use cases where this feature would be valuable:
1. Use case 1: ...
2. Use case 2: ...

**Acceptance Criteria**
- [ ] Criteria 1
- [ ] Criteria 2
- [ ] Criteria 3

**Additional context**
Add any other context, mockups, or screenshots about the feature request here.

**Implementation Ideas**
If you have ideas about how this could be implemented, share them here.
```

### Feature Development Process

1. **Discussion Phase**
   - Community discussion on GitHub issue
   - Gather requirements and feedback
   - Define scope and acceptance criteria

2. **Design Phase**
   - Create technical design document
   - Review with maintainers
   - Consider impact on existing features

3. **Implementation Phase**
   - Follow development workflow
   - Regular progress updates
   - Collaborate with reviewers

4. **Testing Phase**
   - Comprehensive testing
   - User acceptance testing
   - Performance validation

## 🚀 Release Process

### Version Strategy

We follow **Semantic Versioning** (SemVer):

- **MAJOR.MINOR.PATCH** (e.g., 1.2.3)
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

### Release Schedule

- **Patch releases**: As needed for critical bug fixes
- **Minor releases**: Monthly feature releases
- **Major releases**: Every 6-12 months

### Release Checklist

1. **Pre-release**
   - [ ] All planned features merged
   - [ ] All tests passing
   - [ ] Documentation updated
   - [ ] CHANGELOG.md updated
   - [ ] Version numbers updated

2. **Release**
   - [ ] Create release branch
   - [ ] Final testing on staging
   - [ ] Create release tag
   - [ ] Build and publish Docker images
   - [ ] Deploy to production

3. **Post-release**
   - [ ] Monitor for issues
   - [ ] Update documentation sites
   - [ ] Announce release
   - [ ] Plan next iteration

## 🌍 Community & Support

### Communication Channels

- **GitHub Discussions**: General questions and discussions
- **GitHub Issues**: Bug reports and feature requests
- **Discord Server**: Real-time chat and community support
- **Mailing List**: Development announcements and updates

### Getting Help

1. **Check Documentation**: Start with README and docs/
2. **Search Issues**: Look for existing solutions
3. **Ask Community**: Use GitHub Discussions or Discord
4. **Report Bug**: Use issue template if it's a bug

### Community Guidelines

- **Be respectful**: Treat all community members with respect
- **Be helpful**: Share knowledge and assist others
- **Be patient**: Allow time for responses
- **Be constructive**: Provide actionable feedback
- **Follow templates**: Use provided templates for consistency

### Recognition

We recognize contributors through:

- **Contributors file**: Listed in CONTRIBUTORS.md
- **Release notes**: Mentioned in changelog
- **GitHub badges**: Contributor status indicators
- **Annual awards**: Outstanding contributor recognition

---

Thank you for contributing to the IoT Monitoring Platform! Your contributions help make this project better for everyone. 🚀

*Last updated: August 4, 2025*
