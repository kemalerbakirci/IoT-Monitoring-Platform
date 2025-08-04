# 🐳 Docker Complete Tutorial for IoT Platform

This comprehensive guide teaches Docker from basics to advanced concepts, specifically tailored for your IoT Monitoring Platform.

## 📋 Table of Contents

1. [Docker Fundamentals](#docker-fundamentals)
2. [Understanding Your Project's Docker Setup](#understanding-your-projects-docker-setup)
3. [Docker Commands Reference](#docker-commands-reference)
4. [Working with Your IoT Platform](#working-with-your-iot-platform)
5. [Troubleshooting Docker Issues](#troubleshooting-docker-issues)
6. [Production Best Practices](#production-best-practices)
7. [Advanced Docker Concepts](#advanced-docker-concepts)

## 🏗️ Docker Fundamentals

### What is Docker?

**Docker** is like a **shipping container system for software**. Just as shipping containers standardize how goods are transported, Docker containers standardize how applications run.

#### Key Analogy: Shipping Container
```
Physical World          →    Docker World
================             =============
Shipping Container      →    Docker Container
Cargo/Goods            →    Your Application
Ship                   →    Docker Host (your computer)
Port                   →    Docker Registry (Docker Hub)
Manifest               →    Dockerfile
```

### Core Docker Concepts

#### 1. **Images** (The Blueprint)
```bash
# Think of an image as a template or blueprint
# Like a stamped cookie cutter - you can make many cookies from one cutter

# List all images on your system
docker images

# Pull an image from Docker Hub
docker pull postgres:13
docker pull python:3.9-slim
```

#### 2. **Containers** (The Running Instance)
```bash
# A container is a running instance of an image
# Like cookies made from the cookie cutter

# List running containers
docker ps

# List all containers (running + stopped)
docker ps -a

# Start a simple container
docker run hello-world
```

#### 3. **Dockerfile** (The Recipe)
```dockerfile
# This is like a recipe that tells Docker how to build your image

FROM python:3.9-slim          # Start with Python base
WORKDIR /app                  # Set working directory
COPY requirements.txt .       # Copy dependency list
RUN pip install -r requirements.txt  # Install dependencies
COPY . .                      # Copy application code
EXPOSE 8000                   # Document which port to expose
CMD ["python", "app.py"]      # How to start the application
```

#### 4. **Docker Compose** (The Orchestra Conductor)
```yaml
# Docker Compose manages multiple containers as one application
# Like a conductor managing an orchestra

version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
  database:
    image: postgres:13
    environment:
      POSTGRES_PASSWORD: mypassword
```

### Docker vs Virtual Machines

```
Virtual Machines              Docker Containers
================              ==================
Heavy (GBs)                   Lightweight (MBs)
Full OS per VM                Shared OS kernel
Minutes to start              Seconds to start
High resource usage           Low resource usage
Complete isolation            Process-level isolation
```

## 🔍 Understanding Your Project's Docker Setup

Let's examine your IoT Platform step by step:

### Architecture Overview
```
Your IoT Platform Docker Architecture:
=====================================

┌─────────────────────────────────────────────────────────┐
│                 Host Machine (Your Computer)            │
│  ┌─────────────────────────────────────────────────────┐│
│  │              Docker Network                         ││
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐  ││
│  │  │Frontend │ │Backend  │ │Database │ │  MQTT   │  ││
│  │  │:3000    │ │:8000    │ │:5432    │ │ :1883   │  ││
│  │  │         │ │         │ │         │ │         │  ││
│  │  │ React   │ │FastAPI  │ │Postgres │ │Mosquitto│  ││
│  │  │ App     │ │ Python  │ │SQL      │ │ Broker  │  ││
│  │  └─────────┘ └─────────┘ └─────────┘ └─────────┘  ││
│  └─────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────┘
         ↑          ↑          ↑          ↑
    localhost:3000 :8000     :5432      :1883
```

### Service Breakdown

#### 1. **Frontend Service** (React + Nginx)
```yaml
frontend:
  build:
    context: ./frontend    # Build from frontend directory
    dockerfile: Dockerfile # Use this Dockerfile
  container_name: iot-frontend
  ports:
    - "3000:3000"         # Map host:3000 → container:3000
  depends_on:
    - backend             # Wait for backend to start
```

**What this does:**
- Builds your React application
- Serves it using Nginx web server
- Makes it accessible at `http://localhost:3000`
- Automatically connects to backend API

#### 2. **Backend Service** (FastAPI + Python)
```yaml
backend:
  build:
    context: ./backend
    dockerfile: Dockerfile
  container_name: iot-backend
  env_file:
    - ./backend/configure.env  # Load environment variables
  ports:
    - "8000:8000"
  depends_on:
    database:
      condition: service_healthy  # Wait for DB to be ready
```

**What this does:**
- Builds your Python FastAPI application
- Loads configuration from environment file
- Exposes API at `http://localhost:8000`
- Waits for database to be ready before starting

#### 3. **Database Service** (PostgreSQL)
```yaml
database:
  image: postgres:13        # Use official PostgreSQL image
  container_name: iot-database
  environment:
    POSTGRES_DB: iot_platform
    POSTGRES_USER: iot_user
    POSTGRES_PASSWORD: iot_password
  volumes:
    - postgres_data:/var/lib/postgresql/data  # Persistent storage
  healthcheck:
    test: ["CMD", "pg_isready", "-U", "iot_user"]
```

**What this does:**
- Runs PostgreSQL database server
- Creates database with specified credentials
- Stores data persistently (survives container restarts)
- Provides health check for other services

#### 4. **MQTT Broker Service** (Eclipse Mosquitto)
```yaml
mqtt-broker:
  image: eclipse-mosquitto:2
  container_name: iot-mqtt-broker
  volumes:
    - ./mosquitto.conf:/mosquitto/config/mosquitto.conf
  ports:
    - "1883:1883"  # MQTT protocol
    - "9001:9001"  # WebSocket for MQTT
```

**What this does:**
- Runs MQTT message broker
- Handles communication with IoT devices
- Provides both TCP and WebSocket interfaces

## 🛠️ Docker Commands Reference

### Basic Commands

#### **Images Management**
```bash
# List all images
docker images

# Pull an image from Docker Hub
docker pull postgres:13

# Build an image from Dockerfile
docker build -t my-app .

# Remove an image
docker rmi image-name

# Remove unused images
docker image prune
```

#### **Container Management**
```bash
# Run a container
docker run -d --name my-container nginx

# List running containers
docker ps

# List all containers
docker ps -a

# Stop a container
docker stop container-name

# Start a stopped container
docker start container-name

# Remove a container
docker rm container-name

# Remove all stopped containers
docker container prune
```

#### **Container Interaction**
```bash
# Execute command in running container
docker exec -it container-name bash

# View container logs
docker logs container-name

# Follow logs in real-time
docker logs -f container-name

# Copy files to/from container
docker cp file.txt container-name:/app/
docker cp container-name:/app/file.txt ./
```

### Docker Compose Commands

#### **Service Management**
```bash
# Start all services
docker-compose up

# Start in background (detached mode)
docker-compose up -d

# Stop all services
docker-compose down

# Restart services
docker-compose restart

# View service status
docker-compose ps
```

#### **Building and Updates**
```bash
# Build or rebuild services
docker-compose build

# Build without cache
docker-compose build --no-cache

# Pull latest images
docker-compose pull

# Start specific service
docker-compose up backend
```

#### **Logs and Debugging**
```bash
# View logs for all services
docker-compose logs

# View logs for specific service
docker-compose logs backend

# Follow logs in real-time
docker-compose logs -f

# View last 100 lines
docker-compose logs --tail=100
```

## 🚀 Working with Your IoT Platform

### Complete Workflow

#### **1. Initial Setup**
```bash
# Clone your project
git clone <your-repo>
cd iot-monitoring-platform

# Copy environment template
cp backend/configure.env.example backend/configure.env

# Edit configuration (replace CHANGE_THIS_* values)
nano backend/configure.env
```

#### **2. Build and Start**
```bash
# Build all services
docker-compose build

# Start all services
docker-compose up -d

# Check status
docker-compose ps
```

#### **3. Access Your Application**
```bash
# Frontend: Open browser to http://localhost:3000
# Backend API: http://localhost:8000
# API Documentation: http://localhost:8000/docs

# Test API
curl http://localhost:8000/health
```

#### **4. Development Workflow**
```bash
# View real-time logs
docker-compose logs -f backend

# Make code changes, then restart specific service
docker-compose restart backend

# Rebuild after dependency changes
docker-compose build backend
docker-compose up -d backend
```

#### **5. Database Operations**
```bash
# Connect to database
docker-compose exec database psql -U iot_user -d iot_platform

# Run SQL commands
docker-compose exec database psql -U iot_user -d iot_platform -c "SELECT * FROM devices;"

# Backup database
docker-compose exec database pg_dump -U iot_user iot_platform > backup.sql

# Restore database
cat backup.sql | docker-compose exec -T database psql -U iot_user -d iot_platform
```

#### **6. MQTT Testing**
```bash
# Install MQTT clients
sudo apt-get install mosquitto-clients

# Subscribe to messages
mosquitto_sub -h localhost -t "devices/+/telemetry"

# Publish test message
mosquitto_pub -h localhost -t "devices/1/telemetry" -m '{"temperature": 23.5}'
```

### Development Tips

#### **Hot Reload Setup**
```yaml
# For development, mount source code as volume
services:
  backend:
    volumes:
      - ./backend/app:/app/app  # Live code updates
    environment:
      - RELOAD=true            # Enable auto-reload
```

#### **Debug Mode**
```bash
# Start single service with logs
docker-compose up backend

# Connect to running container
docker-compose exec backend bash

# Install additional packages in running container
docker-compose exec backend pip install ipdb

# Debug Python code
docker-compose exec backend python -c "import app.main; print('Debug mode')"
```

## 🔧 Troubleshooting Docker Issues

### Common Problems and Solutions

#### **1. Port Already in Use**
```bash
# Error: "Port 3000 is already allocated"

# Find what's using the port
sudo lsof -i :3000

# Kill the process
sudo kill -9 <PID>

# Or use different port in docker-compose.yml
ports:
  - "3001:3000"  # Use port 3001 instead
```

#### **2. Container Won't Start**
```bash
# Check logs for errors
docker-compose logs backend

# Common issues and fixes:
# - Missing environment variables
# - Database not ready
# - Port conflicts
# - File permission issues

# Rebuild from scratch
docker-compose down
docker-compose build --no-cache
docker-compose up
```

#### **3. Database Connection Issues**
```bash
# Test database connectivity
docker-compose exec backend python -c "
import psycopg2
try:
    conn = psycopg2.connect('postgresql://iot_user:iot_password@database:5432/iot_platform')
    print('✅ Database connected')
except Exception as e:
    print(f'❌ Connection failed: {e}')
"

# Common fixes:
# - Wait for database to fully initialize
# - Check credentials in configure.env
# - Ensure database service is healthy
```

#### **4. Frontend Can't Reach Backend**
```bash
# Check if backend is running
curl http://localhost:8000/health

# Check frontend configuration
# Ensure API_BASE_URL points to correct backend

# CORS issues - update backend CORS settings:
# In backend/app/main.py:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

#### **5. Out of Disk Space**
```bash
# Check Docker disk usage
docker system df

# Clean up unused resources
docker system prune -a

# Remove unused volumes
docker volume prune

# Remove specific volumes
docker volume ls
docker volume rm volume_name
```

#### **6. Container Performance Issues**
```bash
# Monitor resource usage
docker stats

# Limit container resources
services:
  backend:
    deploy:
      resources:
        limits:
          memory: 512M
          cpus: '0.5'
```

### Debugging Techniques

#### **1. Interactive Container Access**
```bash
# Access running container
docker-compose exec backend bash

# Or start new container for debugging
docker run -it --rm python:3.9-slim bash

# Install debugging tools
apt-get update && apt-get install -y curl vim htop
```

#### **2. Network Debugging**
```bash
# Check container network
docker network ls
docker network inspect iot-monitoring-platform_default

# Test connectivity between containers
docker-compose exec backend ping database
docker-compose exec backend nslookup database
```

#### **3. File System Debugging**
```bash
# Check file permissions
docker-compose exec backend ls -la /app

# Check mounted volumes
docker-compose exec backend df -h

# Copy files for inspection
docker cp iot-backend:/app/logs/app.log ./debug.log
```

## 🏭 Production Best Practices

### **1. Multi-stage Builds**
```dockerfile
# Optimize image size and security
FROM node:18 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build

FROM nginx:alpine AS production
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### **2. Health Checks**
```dockerfile
# Add health check to Dockerfile
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1
```

```yaml
# Or in docker-compose.yml
services:
  backend:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

### **3. Resource Limits**
```yaml
services:
  backend:
    deploy:
      resources:
        limits:
          memory: 1G
          cpus: '1.0'
        reservations:
          memory: 512M
          cpus: '0.5'
      restart_policy:
        condition: on-failure
        delay: 5s
        max_attempts: 3
```

### **4. Security Hardening**
```dockerfile
# Run as non-root user
FROM python:3.9-slim
RUN groupadd -r appuser && useradd -r -g appuser appuser
COPY --chown=appuser:appuser . /app
USER appuser

# Read-only root filesystem
docker run --read-only --tmpfs /tmp myapp
```

### **5. Logging Configuration**
```yaml
services:
  backend:
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

### **6. Secrets Management**
```yaml
# Use Docker secrets in production
version: '3.8'
services:
  backend:
    secrets:
      - db_password
    environment:
      - DB_PASSWORD_FILE=/run/secrets/db_password

secrets:
  db_password:
    external: true
```

## 🎓 Advanced Docker Concepts

### **1. Custom Networks**
```yaml
networks:
  frontend-tier:
  backend-tier:
    internal: true  # No external access

services:
  frontend:
    networks:
      - frontend-tier
  backend:
    networks:
      - frontend-tier
      - backend-tier
  database:
    networks:
      - backend-tier  # Only backend can access
```

### **2. Volume Management**
```yaml
volumes:
  postgres_data:
    driver: local
    driver_opts:
      type: none
      o: bind
      device: /path/to/data

  shared_files:
    driver: nfs
    driver_opts:
      share: nfs-server:/path/to/share
```

### **3. Environment-specific Configurations**
```bash
# Multiple compose files
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up

# Environment variables
COMPOSE_FILE=docker-compose.yml:docker-compose.prod.yml
```

### **4. Container Orchestration with Docker Swarm**
```bash
# Initialize swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.yml iot-platform

# Scale services
docker service scale iot-platform_backend=3
```

### **5. Performance Monitoring**
```bash
# Container resource usage
docker stats

# System-wide Docker info
docker system info

# Event monitoring
docker events

# Image layer analysis
docker history image-name
```

---

## 🎯 Key Takeaways

1. **Docker simplifies deployment** by packaging everything your app needs
2. **Containers are isolated** but can communicate through networks
3. **Docker Compose manages multi-container applications** like your IoT platform
4. **Your project is already well-structured** for Docker deployment
5. **Security requires careful handling of secrets** and proper configuration
6. **Production needs additional considerations** like health checks and resource limits

**Next Steps:**
1. Practice with the commands above
2. Experiment with your IoT platform
3. Read the security guide for production deployment
4. Explore advanced features as your project grows

Remember: Docker is a powerful tool, but like any tool, it requires understanding and practice to use effectively! 🚀
