# Backend Dockerfile for IoT Monitoring Platform
# ============================================
#
# This Dockerfile creates a container image for our Python FastAPI backend.
# 
# Key Concepts for Beginners:
# ---------------------------
# 1. Base Image: We start with a pre-built Python image
# 2. Working Directory: Set where our app files will live
# 3. Dependencies: Install Python packages first (for better caching)
# 4. Application Code: Copy our source code
# 5. Expose Port: Tell Docker which port our app uses
# 6. Start Command: How to run our application

# Use Python 3.9 slim image as base
# Slim images are smaller and more secure than full images
FROM python:3.9-slim

# Set metadata for the image
LABEL maintainer="IoT Platform Team"
LABEL description="Backend service for IoT Monitoring Platform"
LABEL version="1.0.0"

# Set environment variables
# PYTHONUNBUFFERED: Ensures Python output is sent straight to terminal
# PYTHONDONTWRITEBYTECODE: Prevents Python from writing .pyc files
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Set working directory inside the container
# All subsequent commands will run from this directory
WORKDIR /app

# Install system dependencies
# Update package list and install required system packages
RUN apt-get update && apt-get install -y \
    gcc \
    curl \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file first
# This allows Docker to cache the dependency installation layer
# If only code changes, dependencies don't need to be reinstalled
COPY requirements.txt .

# Install Python dependencies
# --no-cache-dir: Don't cache packages (saves space)
# --upgrade: Upgrade pip to latest version
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
# Copy all application files to the container
COPY . .

# Create a non-root user for security
# Running as root in containers is a security risk
RUN useradd --create-home --shell /bin/bash app
RUN chown -R app:app /app
USER app

# Expose port 8000
# This documents that our app listens on port 8000
# Note: This doesn't actually publish the port, just documents it
EXPOSE 8000

# Health check
# Docker will periodically check if our app is healthy
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/ping || exit 1

# Default command to run the application
# This starts our FastAPI application with uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
