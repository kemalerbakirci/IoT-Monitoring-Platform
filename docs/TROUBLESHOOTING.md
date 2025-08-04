# 🛠️ Troubleshooting Guide

This comprehensive troubleshooting guide helps you diagnose and resolve common issues with the IoT Monitoring Platform. The guide is organized by component and includes step-by-step solutions, diagnostic commands, and preventive measures.

## 📋 Table of Contents

1. [Quick Diagnostic Commands](#quick-diagnostic-commands)
2. [Common Issues Overview](#common-issues-overview)
3. [Docker & Container Issues](#docker--container-issues)
4. [Database Problems](#database-problems)
5. [Backend API Issues](#backend-api-issues)
6. [Frontend Problems](#frontend-problems)
7. [MQTT Broker Issues](#mqtt-broker-issues)
8. [WebSocket Connection Problems](#websocket-connection-problems)
9. [Network & Connectivity Issues](#network--connectivity-issues)
10. [Performance Problems](#performance-problems)
11. [Security Issues](#security-issues)
12. [Data Issues](#data-issues)
13. [Deployment Problems](#deployment-problems)
14. [Monitoring & Logging Issues](#monitoring--logging-issues)
15. [Prevention & Best Practices](#prevention--best-practices)

## 🚀 Quick Diagnostic Commands

### System Status Check
```bash
#!/bin/bash
# Quick system health check

echo "=== IoT Platform Health Check ==="

# Check Docker services
echo "Docker services status:"
docker-compose ps

# Check API health
echo -e "\nAPI Health:"
curl -s http://localhost:8000/health | jq '.' || echo "API not responding"

# Check database connectivity
echo -e "\nDatabase connectivity:"
docker-compose exec -T postgres pg_isready -U iot_user -d iot_monitoring

# Check MQTT broker
echo -e "\nMQTT Broker status:"
mosquitto_pub -h localhost -t health/check -m "ping" 2>&1 | head -1

# Check frontend accessibility
echo -e "\nFrontend accessibility:"
curl -s -o /dev/null -w "Status: %{http_code}\n" http://localhost:3000

# Check disk space
echo -e "\nDisk space:"
df -h | grep -E "/$|/var"

# Check memory usage
echo -e "\nMemory usage:"
free -h

echo -e "\n=== Health Check Complete ==="
```

### Service Logs Quick View
```bash
# View recent logs for all services
docker-compose logs --tail=50 --follow

# View specific service logs
docker-compose logs backend --tail=100
docker-compose logs frontend --tail=100
docker-compose logs postgres --tail=100
docker-compose logs mqtt-broker --tail=100
```

### Resource Usage Monitor
```bash
# Monitor container resource usage
docker stats

# Monitor system resources
htop  # or top

# Check network connections
netstat -tlnp | grep -E ":8000|:3000|:5432|:1883"
```

## 📝 Common Issues Overview

### Issue Priority Matrix
| Priority | Category | Examples |
|----------|----------|----------|
| **Critical** | System Down | Database unavailable, API completely down, all containers stopped |
| **High** | Data Loss | Failed backups, corrupted database, missing telemetry data |
| **Medium** | Performance | Slow API responses, high CPU usage, memory leaks |
| **Low** | UI/UX | Minor display issues, slow frontend loading, styling problems |

### Most Common Issues (90% of problems)
1. **Container startup failures** (25%)
2. **Database connection errors** (20%)
3. **Port conflicts** (15%)
4. **Environment variable issues** (10%)
5. **Network connectivity problems** (10%)
6. **File permission issues** (10%)

## 🐳 Docker & Container Issues

### Container Won't Start

#### Symptoms
- Container exits immediately
- "Exited (1)" status in `docker-compose ps`
- Error messages in container logs

#### Diagnosis
```bash
# Check container status
docker-compose ps

# View detailed logs
docker-compose logs [service-name]

# Check container configuration
docker-compose config

# Inspect container
docker inspect [container-name]
```

#### Solutions

**1. Environment Variable Issues**
```bash
# Check environment variables
docker-compose exec backend env | grep -E "DATABASE|MQTT"

# Verify .env file exists and is properly formatted
cat backend/configure.env

# Common fixes:
# - Remove quotes around environment values
# - Check for trailing spaces
# - Ensure no special characters are unescaped
```

**2. Port Conflicts**
```bash
# Check if ports are already in use
sudo netstat -tlnp | grep -E ":8000|:3000|:5432|:1883"

# Find process using port
sudo lsof -i :8000

# Kill conflicting process
sudo kill -9 [PID]

# Or change port in docker-compose.yml
```

**3. Image Build Failures**
```bash
# Rebuild with no cache
docker-compose build --no-cache [service-name]

# Check Dockerfile syntax
docker build --no-cache -t test-image ./backend

# Clear Docker cache
docker system prune -a
```

**4. Volume Mount Issues**
```bash
# Check volume permissions
ls -la /path/to/volume

# Fix permissions
sudo chown -R $(id -u):$(id -g) /path/to/volume

# Check SELinux (CentOS/RHEL)
sudo setsebool -P container_manage_cgroup on
```

### Out of Memory Issues

#### Symptoms
- Containers being killed (OOMKilled)
- Slow performance
- "Cannot allocate memory" errors

#### Solutions
```bash
# Check memory usage
docker stats

# Increase memory limits in docker-compose.yml
services:
  backend:
    deploy:
      resources:
        limits:
          memory: 1G
        reservations:
          memory: 512M

# Optimize application memory usage
# - Enable pagination for large datasets
# - Implement connection pooling
# - Clear unused variables in Python
```

### Docker Daemon Issues

#### Common Problems
```bash
# Docker daemon not running
sudo systemctl status docker
sudo systemctl start docker

# Docker socket permission issues
sudo usermod -aG docker $USER
# Logout and login again

# Docker disk space issues
docker system df
docker system prune -a
```

## 🗄️ Database Problems

### Database Connection Failures

#### Symptoms
- "Connection refused" errors
- "Password authentication failed"
- "Database does not exist"

#### Diagnosis Commands
```bash
# Test database connectivity
docker-compose exec backend python -c "
import psycopg2
import os
try:
    conn = psycopg2.connect(os.getenv('DATABASE_URL'))
    print('✅ Database connection successful')
    conn.close()
except Exception as e:
    print(f'❌ Database connection failed: {e}')
"

# Check database logs
docker-compose logs postgres

# Check if database is accepting connections
docker-compose exec postgres pg_isready -U iot_user -d iot_monitoring

# List databases
docker-compose exec postgres psql -U iot_user -l
```

#### Solutions

**1. Database Not Ready**
```bash
# Wait for database to initialize (first startup can take time)
# Check initialization logs
docker-compose logs postgres | grep "database system is ready"

# Add health check to docker-compose.yml
postgres:
  image: postgres:13
  healthcheck:
    test: ["CMD-SHELL", "pg_isready -U iot_user -d iot_monitoring"]
    interval: 30s
    timeout: 10s
    retries: 5
```

**2. Wrong Credentials**
```bash
# Verify environment variables
docker-compose exec postgres env | grep POSTGRES

# Reset database password
docker-compose exec postgres psql -U postgres -c "
ALTER USER iot_user PASSWORD 'new_password';
"

# Update environment variables accordingly
```

**3. Database Does Not Exist**
```bash
# Create database manually
docker-compose exec postgres createdb -U postgres iot_monitoring

# Or connect and create
docker-compose exec postgres psql -U postgres -c "
CREATE DATABASE iot_monitoring;
CREATE USER iot_user WITH PASSWORD 'iot_password';
GRANT ALL PRIVILEGES ON DATABASE iot_monitoring TO iot_user;
"
```

### Database Performance Issues

#### Symptoms
- Slow query responses
- High CPU usage on database container
- Connection timeouts

#### Diagnosis
```sql
-- Check slow queries
SELECT query, mean_time, calls 
FROM pg_stat_statements 
ORDER BY mean_time DESC 
LIMIT 10;

-- Check database size
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables 
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;

-- Check active connections
SELECT count(*), state 
FROM pg_stat_activity 
GROUP BY state;
```

#### Solutions
```bash
# Optimize PostgreSQL configuration
# Edit postgresql.conf or use environment variables
echo "
shared_buffers = 256MB
effective_cache_size = 1GB
work_mem = 16MB
checkpoint_completion_target = 0.9
" >> postgresql.conf

# Add database indexes
docker-compose exec postgres psql -U iot_user -d iot_monitoring -c "
CREATE INDEX IF NOT EXISTS idx_telemetry_device_timestamp 
ON telemetry (device_id, timestamp DESC);
"

# Vacuum and analyze tables
docker-compose exec postgres psql -U iot_user -d iot_monitoring -c "
VACUUM ANALYZE;
"
```

### Database Corruption

#### Symptoms
- Database won't start
- Corruption errors in logs
- Data inconsistencies

#### Recovery Steps
```bash
# 1. Stop all services
docker-compose down

# 2. Backup current state (even if corrupted)
docker run --rm -v iot-monitoring-platform_postgres_data:/data -v $(pwd)/backups:/backup alpine cp -r /data /backup/corrupted_$(date +%Y%m%d)

# 3. Try to repair
docker-compose up postgres
docker-compose exec postgres pg_resetwal -f /var/lib/postgresql/data

# 4. If repair fails, restore from backup
./scripts/restore_database.sh /backups/latest_backup.sql.gz

# 5. Restart all services
docker-compose up -d
```

## 🚀 Backend API Issues

### API Server Won't Start

#### Common Causes & Solutions

**1. Import Errors**
```bash
# Check Python dependencies
docker-compose exec backend pip list

# Install missing dependencies
docker-compose exec backend pip install -r requirements.txt

# Check for syntax errors
docker-compose exec backend python -m py_compile app/main.py
```

**2. Port Binding Issues**
```bash
# Check if port 8000 is already in use
sudo netstat -tlnp | grep :8000

# Change port in docker-compose.yml if needed
services:
  backend:
    ports:
      - "8001:8000"  # Change external port
```

**3. Database Migration Issues**
```bash
# Run migrations manually
docker-compose exec backend alembic upgrade head

# Check migration status
docker-compose exec backend alembic current

# Create new migration if needed
docker-compose exec backend alembic revision --autogenerate -m "fix_issue"
```

### API Endpoints Returning Errors

#### 500 Internal Server Error
```bash
# Check backend logs
docker-compose logs backend | grep ERROR

# Common causes:
# 1. Database connection lost
# 2. Unhandled exceptions
# 3. Missing environment variables

# Debug with Python
docker-compose exec backend python -c "
from app.database import get_db
next(get_db()).execute('SELECT 1')
print('Database OK')
"
```

#### 404 Not Found
```bash
# Check API routes
docker-compose exec backend python -c "
from app.main import app
for route in app.routes:
    print(f'{route.methods} {route.path}')
"

# Verify URL patterns
curl -v http://localhost:8000/devices/
curl -v http://localhost:8000/docs  # FastAPI documentation
```

#### 422 Validation Error
```bash
# Check request format
curl -X POST "http://localhost:8000/devices/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Test Device", "type": "Test"}' \
  -v

# Check schema definitions
docker-compose exec backend python -c "
from app.schemas import DeviceCreate
print(DeviceCreate.schema())
"
```

### Performance Issues

#### Slow API Responses
```bash
# Check response times
curl -w "Time: %{time_total}s\n" -o /dev/null -s http://localhost:8000/devices/

# Profile slow endpoints
docker-compose exec backend python -c "
import cProfile
import pstats
from app.main import app
# Profile specific endpoint
"

# Check database query performance
# Enable SQL query logging in main.py
import logging
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)
```

## 🌐 Frontend Problems

### Frontend Won't Load

#### White Screen / Blank Page
```bash
# Check browser console for errors
# Open Developer Tools (F12) -> Console

# Check if frontend container is running
docker-compose ps frontend

# Check nginx logs
docker-compose logs frontend

# Verify files are built correctly
docker-compose exec frontend ls -la /usr/share/nginx/html/
```

#### Build Failures
```bash
# Check build logs
docker-compose logs frontend | grep -i error

# Common issues:
# 1. Node modules not installed
# 2. Syntax errors in JavaScript/React
# 3. Missing dependencies

# Rebuild frontend
docker-compose build --no-cache frontend

# Check Node.js version compatibility
docker-compose exec frontend node --version
docker-compose exec frontend npm --version
```

### API Connection Issues

#### CORS Errors
```bash
# Check browser console for CORS errors
# Common error: "blocked by CORS policy"

# Fix: Update backend CORS settings
# In app/main.py:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Add frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

#### API Not Reachable
```bash
# Check API configuration in frontend
docker-compose exec frontend cat /usr/share/nginx/html/assets/*.js | grep -o "http[s]*://[^\"]*api"

# Common issue: Hard-coded localhost URLs
# Fix: Use relative URLs or environment variables

# Check nginx proxy configuration
docker-compose exec frontend cat /etc/nginx/nginx.conf
```

### Real-time Data Issues

#### WebSocket Connection Failures
```bash
# Test WebSocket connection
wscat -c ws://localhost:8000/ws

# Check browser WebSocket connection
# In browser console:
const ws = new WebSocket('ws://localhost:8000/ws');
ws.onopen = () => console.log('Connected');
ws.onerror = (e) => console.error('Error:', e);

# Check nginx WebSocket proxy
# Ensure nginx.conf has WebSocket upgrade headers
```

## 📡 MQTT Broker Issues

### MQTT Broker Won't Start

#### Port Conflicts
```bash
# Check if MQTT ports are in use
sudo netstat -tlnp | grep -E ":1883|:9001"

# Kill conflicting processes
sudo lsof -ti:1883 | xargs sudo kill -9

# Or change ports in docker-compose.yml
```

#### Configuration Issues
```bash
# Check MQTT broker logs
docker-compose logs mqtt-broker

# Verify configuration file
docker-compose exec mqtt-broker cat /mosquitto/config/mosquitto.conf

# Test basic MQTT functionality
mosquitto_pub -h localhost -p 1883 -t test/topic -m "hello"
mosquitto_sub -h localhost -p 1883 -t test/topic
```

### MQTT Connection Authentication

#### Authentication Failures
```bash
# Check authentication logs
docker-compose logs mqtt-broker | grep -i auth

# Verify password file
docker-compose exec mqtt-broker cat /mosquitto/config/passwd

# Create/update user passwords
docker-compose exec mqtt-broker mosquitto_passwd -b /mosquitto/config/passwd username password

# Restart MQTT broker after password changes
docker-compose restart mqtt-broker
```

### MQTT Message Issues

#### Messages Not Being Received
```bash
# Test MQTT connectivity step by step

# 1. Test without authentication
mosquitto_pub -h localhost -p 1883 -t test/topic -m "test message"
mosquitto_sub -h localhost -p 1883 -t test/topic

# 2. Test with authentication
mosquitto_pub -h localhost -p 1883 -u username -P password -t test/topic -m "test"
mosquitto_sub -h localhost -p 1883 -u username -P password -t test/topic

# 3. Check ACL permissions
docker-compose exec mqtt-broker cat /mosquitto/config/acl

# 4. Test from backend application
docker-compose exec backend python -c "
import paho.mqtt.client as mqtt
client = mqtt.Client()
client.connect('mqtt-broker', 1883, 60)
client.publish('test/topic', 'hello from backend')
"
```

## 🔌 WebSocket Connection Problems

### WebSocket Connection Drops

#### Symptoms
- Real-time updates stop working
- "WebSocket disconnected" messages
- Charts not updating

#### Diagnosis & Solutions
```bash
# Check WebSocket endpoint
curl -i -N -H "Connection: Upgrade" -H "Upgrade: websocket" -H "Sec-WebSocket-Version: 13" -H "Sec-WebSocket-Key: test" http://localhost:8000/ws

# Test WebSocket connection persistence
# In browser console:
const ws = new WebSocket('ws://localhost:8000/ws');
let pingInterval = setInterval(() => {
    if (ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({type: 'ping'}));
    }
}, 30000);

# Check nginx WebSocket configuration
# Ensure nginx.conf includes:
proxy_http_version 1.1;
proxy_set_header Upgrade $http_upgrade;
proxy_set_header Connection "upgrade";
proxy_read_timeout 86400;
```

### WebSocket Performance Issues

#### High Memory Usage
```python
# In backend websocket.py, add connection cleanup
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        try:
            await websocket.close()
        except:
            pass
    
    async def cleanup_dead_connections(self):
        dead_connections = []
        for connection in self.active_connections:
            try:
                await connection.ping()
            except:
                dead_connections.append(connection)
        
        for dead_conn in dead_connections:
            await self.disconnect(dead_conn)
```

## 🌐 Network & Connectivity Issues

### Container Network Issues

#### Containers Can't Communicate
```bash
# Check Docker network
docker network ls
docker network inspect iot-monitoring-platform_default

# Test connectivity between containers
docker-compose exec backend ping postgres
docker-compose exec backend nslookup postgres

# Check if services are using correct hostnames
# Use service names from docker-compose.yml, not localhost
```

#### DNS Resolution Issues
```bash
# Check container DNS
docker-compose exec backend nslookup google.com
docker-compose exec backend cat /etc/resolv.conf

# Fix DNS issues
# Add to docker-compose.yml:
services:
  backend:
    dns:
      - 8.8.8.8
      - 8.8.4.4
```

### Firewall Issues

#### Ports Blocked by Firewall
```bash
# Check firewall status (Ubuntu/Debian)
sudo ufw status

# Open required ports
sudo ufw allow 8000/tcp  # Backend API
sudo ufw allow 3000/tcp  # Frontend
sudo ufw allow 1883/tcp  # MQTT
sudo ufw allow 5432/tcp  # PostgreSQL (if external access needed)

# For CentOS/RHEL
sudo firewall-cmd --list-all
sudo firewall-cmd --add-port=8000/tcp --permanent
sudo firewall-cmd --reload
```

## ⚡ Performance Problems

### High CPU Usage

#### Diagnosis
```bash
# Monitor container CPU usage
docker stats

# Check system processes
top -p $(docker inspect --format '{{.State.Pid}}' $(docker-compose ps -q backend))

# Profile Python application
docker-compose exec backend python -m cProfile -o profile.stats app/main.py
```

#### Solutions
```python
# Optimize database queries
# Add pagination to large datasets
@app.get("/devices/{device_id}/telemetry")
async def get_telemetry(
    device_id: int,
    limit: int = Query(100, le=1000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    return db.query(Telemetry).filter(
        Telemetry.device_id == device_id
    ).offset(offset).limit(limit).all()

# Use connection pooling
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=20,
    max_overflow=30,
    pool_recycle=3600
)
```

### Memory Leaks

#### Identification
```bash
# Monitor memory usage over time
watch "docker stats --no-stream | head -5"

# Check for memory leaks in Python
docker-compose exec backend python -c "
import tracemalloc
tracemalloc.start()
# Run your application
snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics('lineno')
for stat in top_stats[:10]:
    print(stat)
"
```

#### Solutions
```python
# Properly close database connections
from contextlib import contextmanager

@contextmanager
def get_db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Use proper async context managers
async def process_telemetry_data():
    async with aiohttp.ClientSession() as session:
        # Use session for HTTP requests
        pass
```

### Disk Space Issues

#### Monitor Disk Usage
```bash
# Check overall disk space
df -h

# Check Docker disk usage
docker system df

# Find largest files/directories
du -h --max-depth=1 /var/lib/docker

# Clean up Docker resources
docker system prune -a
docker volume prune
```

#### Log Management
```bash
# Check log sizes
docker-compose logs --no-color | wc -l

# Implement log rotation
# In docker-compose.yml:
services:
  backend:
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

## 🔒 Security Issues

### Authentication Problems

#### JWT Token Issues
```bash
# Test JWT token generation
docker-compose exec backend python -c "
from app.auth import create_access_token
token = create_access_token(data={'sub': 'test_user'})
print(f'Token: {token}')
"

# Verify token validation
curl -H "Authorization: Bearer YOUR_TOKEN" http://localhost:8000/protected-endpoint
```

#### Password Reset Issues
```bash
# Reset admin password
docker-compose exec backend python -c "
from app.auth import get_password_hash
print(get_password_hash('new_password'))
"

# Update in database
docker-compose exec postgres psql -U iot_user -d iot_monitoring -c "
UPDATE users SET password_hash='NEW_HASH' WHERE username='admin';
"
```

### SSL/TLS Issues

#### Certificate Problems
```bash
# Check certificate validity
openssl x509 -in certs/cert.pem -text -noout

# Verify certificate chain
openssl verify -CAfile certs/ca.crt certs/cert.pem

# Test SSL connection
openssl s_client -connect localhost:443 -servername localhost
```

#### Mixed Content Issues
```bash
# Check for HTTP content on HTTPS pages
# Open browser developer tools -> Security tab

# Fix: Ensure all resources use HTTPS or relative URLs
# Update nginx configuration for proper SSL redirects
```

## 📊 Data Issues

### Missing Telemetry Data

#### Diagnosis Steps
```bash
# Check if devices exist
curl http://localhost:8000/devices/

# Check telemetry data for specific device
curl http://localhost:8000/devices/1/telemetry

# Check MQTT message flow
mosquitto_sub -h localhost -t "devices/+/telemetry" -v

# Check database directly
docker-compose exec postgres psql -U iot_user -d iot_monitoring -c "
SELECT COUNT(*) FROM telemetry WHERE created_at > NOW() - INTERVAL '1 hour';
"
```

#### Solutions
```bash
# Add test telemetry data
curl -X POST "http://localhost:8000/devices/1/telemetry" \
  -H "Content-Type: application/json" \
  -d '{"value": 23.5, "unit": "°C"}'

# Check MQTT service connection
docker-compose exec backend python -c "
from app.mqtt_service import mqtt_client
print(f'MQTT connected: {mqtt_client.is_connected()}')
"
```

### Data Corruption

#### Database Integrity Check
```sql
-- Check for orphaned records
SELECT COUNT(*) FROM telemetry t 
LEFT JOIN devices d ON t.device_id = d.id 
WHERE d.id IS NULL;

-- Check for duplicate records
SELECT device_id, timestamp, COUNT(*) 
FROM telemetry 
GROUP BY device_id, timestamp 
HAVING COUNT(*) > 1;

-- Fix orphaned records
DELETE FROM telemetry WHERE device_id NOT IN (SELECT id FROM devices);
```

## 🚀 Deployment Problems

### Production Deployment Issues

#### Environment Configuration
```bash
# Verify production environment variables
grep -v '^#' .env.production | grep -v '^$'

# Check for missing required variables
required_vars=("DATABASE_URL" "SECRET_KEY" "MQTT_BROKER_HOST")
for var in "${required_vars[@]}"; do
    if [ -z "${!var}" ]; then
        echo "Missing required variable: $var"
    fi
done
```

#### SSL Certificate Issues
```bash
# Verify Let's Encrypt certificates
sudo certbot certificates

# Renew certificates if needed
sudo certbot renew --dry-run

# Update nginx after certificate renewal
docker-compose exec frontend nginx -s reload
```

### Scaling Issues

#### Load Balancing Problems
```bash
# Check if all backend instances are healthy
curl http://backend-1:8000/health
curl http://backend-2:8000/health
curl http://backend-3:8000/health

# Test load balancer distribution
for i in {1..10}; do
    curl -s http://localhost:8000/health | jq '.hostname'
done
```

## 📈 Monitoring & Logging Issues

### Log Aggregation Problems

#### Missing Logs
```bash
# Check log file permissions
ls -la /var/log/iot-platform/

# Verify log configuration
docker-compose exec backend python -c "
import logging
logging.info('Test log message')
"

# Check if logs are being written
tail -f /var/log/iot-platform/app.log
```

### Metrics Collection Issues

#### Prometheus Not Scraping Metrics
```bash
# Check Prometheus targets
curl http://localhost:9090/api/v1/targets

# Verify metrics endpoint
curl http://localhost:8000/metrics

# Test metric format
curl http://localhost:8000/metrics | grep "process_cpu_seconds_total"
```

## 🛡️ Prevention & Best Practices

### Preventive Monitoring

#### Automated Health Checks
```bash
#!/bin/bash
# scripts/continuous_health_check.sh

while true; do
    # API health check
    if ! curl -sf http://localhost:8000/health > /dev/null; then
        echo "$(date): API health check failed" >> /var/log/health_check.log
        # Send alert
    fi
    
    # Database health check
    if ! docker-compose exec -T postgres pg_isready > /dev/null; then
        echo "$(date): Database health check failed" >> /var/log/health_check.log
    fi
    
    sleep 60
done
```

#### Resource Monitoring
```bash
#!/bin/bash
# scripts/resource_monitor.sh

# Monitor disk space
disk_usage=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')
if [ $disk_usage -gt 85 ]; then
    echo "High disk usage: ${disk_usage}%" | mail -s "Disk Space Alert" admin@example.com
fi

# Monitor memory usage
memory_usage=$(free | awk 'NR==2{printf "%.0f", $3*100/$2}')
if [ $memory_usage -gt 85 ]; then
    echo "High memory usage: ${memory_usage}%" | mail -s "Memory Alert" admin@example.com
fi
```

### Configuration Management

#### Version Control for Configs
```bash
# Keep configuration in version control
git add docker-compose.yml
git add nginx.conf
git add mosquitto.conf
git commit -m "Update configuration"

# Use configuration templates
envsubst < nginx.conf.template > nginx.conf
```

#### Automated Backups
```bash
#!/bin/bash
# scripts/automated_backup.sh

# Daily database backup
pg_dump $DATABASE_URL | gzip > backups/db_$(date +%Y%m%d).sql.gz

# Weekly full system backup
tar -czf backups/full_$(date +%Y%m%d).tar.gz \
    --exclude='backups' \
    --exclude='logs' \
    --exclude='*.log' \
    .

# Clean old backups
find backups/ -name "db_*.sql.gz" -mtime +30 -delete
find backups/ -name "full_*.tar.gz" -mtime +90 -delete
```

### Security Hardening

#### Regular Security Updates
```bash
#!/bin/bash
# scripts/security_updates.sh

# Update base images
docker-compose pull

# Rebuild with latest security patches
docker-compose build --no-cache

# Scan for vulnerabilities
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
    aquasec/trivy image your-app:latest
```

#### Security Audit Checklist
- [ ] Change all default passwords
- [ ] Enable SSL/TLS for all communications
- [ ] Implement proper authentication and authorization
- [ ] Regularly update dependencies
- [ ] Monitor security logs
- [ ] Implement rate limiting
- [ ] Use secrets management for sensitive data
- [ ] Enable audit logging
- [ ] Implement network segmentation
- [ ] Regular security vulnerability scans

### Documentation Updates

#### Keep Documentation Current
```bash
# Automated documentation updates
# scripts/update_docs.sh

# Generate API documentation
docker-compose exec backend python -c "
from app.main import app
import json
with open('docs/api_schema.json', 'w') as f:
    json.dump(app.openapi(), f, indent=2)
"

# Update configuration documentation
echo "Last updated: $(date)" >> docs/configuration.md
```

---

This troubleshooting guide should help you quickly identify and resolve most issues with the IoT Monitoring Platform. Remember to always check logs first, verify configuration, and test individual components when troubleshooting complex issues.

For issues not covered in this guide, please check the project's GitHub issues or contact the development team.

*Last updated: August 4, 2025*
