/**
 * API Service for IoT Monitoring Platform
 * ======================================
 * 
 * This module handles all communication with our FastAPI backend.
 * It provides functions to interact with devices and telemetry data.
 * 
 * Key Concepts for Beginners:
 * ---------------------------
 * 1. Axios: JavaScript library for making HTTP requests
 * 2. Base URL: Common prefix for all API endpoints
 * 3. HTTP Methods: GET (read), POST (create), PUT (update), DELETE (remove)
 * 4. Promises: Handle asynchronous operations (requests take time)
 * 5. Error Handling: Deal with network failures and server errors
 */

import axios from 'axios';

// Configuration
const API_BASE_URL = '/api'; // Backend server URL via nginx proxy
const WS_BASE_URL = 'ws://localhost:8000';    // WebSocket server URL - direct backend connection

/**
 * Create axios instance with default configuration
 * This sets up common settings for all API requests
 */
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000, // 10 seconds timeout
  headers: {
    'Content-Type': 'application/json',
  },
});

/**
 * Request interceptor - runs before every request
 * Useful for adding authentication tokens, logging, etc.
 */
api.interceptors.request.use(
  (config) => {
    console.log(`🌐 API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('❌ Request Error:', error);
    return Promise.reject(error);
  }
);

/**
 * Response interceptor - runs after every response
 * Useful for handling common errors, logging, etc.
 */
api.interceptors.response.use(
  (response) => {
    console.log(`✅ API Response: ${response.status} ${response.config.url}`);
    return response;
  },
  (error) => {
    console.error('❌ Response Error:', error.response?.status, error.message);
    
    // Handle common error scenarios
    if (error.response?.status === 404) {
      console.warn('⚠️ Resource not found');
    } else if (error.response?.status === 500) {
      console.error('🔥 Server error');
    } else if (error.code === 'ECONNABORTED') {
      console.error('⏰ Request timeout');
    }
    
    return Promise.reject(error);
  }
);

/**
 * Device API Functions
 * ====================
 */

/**
 * Get all devices from the API
 * 
 * @returns {Promise<Array>} Array of device objects
 */
export const getDevices = async () => {
  try {
    const response = await api.get('/devices/');
    return response.data;
  } catch (error) {
    console.error('Failed to fetch devices:', error);
    throw new Error('Failed to load devices. Please check your connection.');
  }
};

/**
 * Get a specific device by ID
 * 
 * @param {number} deviceId - The device ID to fetch
 * @returns {Promise<Object>} Device object
 */
export const getDevice = async (deviceId) => {
  try {
    const response = await api.get(`/devices/${deviceId}`);
    return response.data;
  } catch (error) {
    console.error(`Failed to fetch device ${deviceId}:`, error);
    if (error.response?.status === 404) {
      throw new Error('Device not found');
    }
    throw new Error('Failed to load device. Please try again.');
  }
};

/**
 * Create a new device
 * 
 * @param {Object} deviceData - Device information
 * @param {string} deviceData.name - Device name
 * @param {string} deviceData.type - Device type
 * @returns {Promise<Object>} Created device object
 */
export const createDevice = async (deviceData) => {
  try {
    // Validate input data
    if (!deviceData.name || !deviceData.type) {
      throw new Error('Device name and type are required');
    }
    
    const response = await api.post('/devices/', deviceData);
    return response.data;
  } catch (error) {
    console.error('Failed to create device:', error);
    
    if (error.response?.status === 422) {
      throw new Error('Invalid device data. Please check your input.');
    }
    
    throw new Error('Failed to create device. Please try again.');
  }
};

/**
 * Telemetry API Functions
 * =======================
 */

/**
 * Get telemetry data for a specific device
 * 
 * @param {number} deviceId - The device ID
 * @param {number} limit - Maximum number of readings to fetch (default: 10)
 * @returns {Promise<Array>} Array of telemetry readings
 */
export const getTelemetry = async (deviceId, limit = 10) => {
  try {
    const response = await api.get(`/devices/${deviceId}/telemetry`, {
      params: { limit }
    });
    return response.data;
  } catch (error) {
    console.error(`Failed to fetch telemetry for device ${deviceId}:`, error);
    
    if (error.response?.status === 404) {
      throw new Error('Device not found');
    }
    
    throw new Error('Failed to load telemetry data. Please try again.');
  }
};

/**
 * Create a new telemetry reading for a device
 * 
 * @param {number} deviceId - The device ID
 * @param {Object} telemetryData - Telemetry information
 * @param {number} telemetryData.value - The sensor reading value
 * @returns {Promise<Object>} Created telemetry object
 */
export const createTelemetry = async (deviceId, telemetryData) => {
  try {
    // Validate input data
    if (typeof telemetryData.value !== 'number') {
      throw new Error('Telemetry value must be a number');
    }
    
    const response = await api.post(`/devices/${deviceId}/telemetry`, telemetryData);
    return response.data;
  } catch (error) {
    console.error(`Failed to create telemetry for device ${deviceId}:`, error);
    
    if (error.response?.status === 404) {
      throw new Error('Device not found');
    } else if (error.response?.status === 422) {
      throw new Error('Invalid telemetry data. Value must be a number.');
    }
    
    throw new Error('Failed to create telemetry reading. Please try again.');
  }
};

/**
 * WebSocket Functions
 * ==================
 */

/**
 * Create a WebSocket connection for real-time updates
 * 
 * @param {Object} options - WebSocket options
 * @param {number} options.deviceId - Optional device ID to subscribe to
 * @param {Function} options.onMessage - Callback for incoming messages
 * @param {Function} options.onOpen - Callback for connection open
 * @param {Function} options.onClose - Callback for connection close
 * @param {Function} options.onError - Callback for connection errors
 * @returns {WebSocket} WebSocket instance
 */
export const createWebSocket = (options = {}) => {
  const { deviceId, onMessage, onOpen, onClose, onError } = options;
  
  // Build WebSocket URL
  let wsUrl = `${WS_BASE_URL}/ws`;
  if (deviceId) {
    wsUrl += `?device_id=${deviceId}`;
  }
  
  console.log(`🔌 Connecting to WebSocket: ${wsUrl}`);
  
  // Create WebSocket connection
  const ws = new WebSocket(wsUrl);
  
  // Set up event handlers
  ws.onopen = (event) => {
    console.log('✅ WebSocket connected');
    if (onOpen) onOpen(event);
  };
  
  ws.onmessage = (event) => {
    try {
      const data = JSON.parse(event.data);
      console.log('📨 WebSocket message:', data);
      if (onMessage) onMessage(data);
    } catch (error) {
      console.error('❌ Failed to parse WebSocket message:', error);
    }
  };
  
  ws.onclose = (event) => {
    console.log('🔌 WebSocket disconnected:', event.code, event.reason);
    if (onClose) onClose(event);
  };
  
  ws.onerror = (error) => {
    console.error('❌ WebSocket error:', error);
    if (onError) onError(error);
  };
  
  return ws;
};

/**
 * Health Check Functions
 * =====================
 */

/**
 * Check if the API server is healthy
 * 
 * @returns {Promise<Object>} Health status
 */
export const checkHealth = async () => {
  try {
    const response = await api.get('/ping');
    return response.data;
  } catch (error) {
    console.error('Health check failed:', error);
    throw new Error('API server is not responding');
  }
};

/**
 * Utility Functions
 * ================
 */

/**
 * Format a date for display
 * 
 * @param {string} dateString - ISO date string
 * @returns {string} Formatted date string
 */
export const formatDate = (dateString) => {
  return new Date(dateString).toLocaleString();
};

/**
 * Format telemetry value with appropriate units
 * 
 * @param {number} value - The telemetry value
 * @param {string} deviceType - Type of device for unit determination
 * @returns {string} Formatted value with units
 */
export const formatTelemetryValue = (value, deviceType = '') => {
  const units = {
    'temperature': '°C',
    'humidity': '%',
    'pressure': 'hPa',
    'light': 'lux',
    'voltage': 'V',
    'current': 'A',
    'power': 'W'
  };
  
  const unit = units[deviceType.toLowerCase()] || '';
  return `${value.toFixed(2)} ${unit}`.trim();
};

// Export the configured axios instance for custom requests
export { api };

// Export base URLs for other components
export { API_BASE_URL, WS_BASE_URL };
