/**
 * Live Telemetry Page Component
 * ============================
 * 
 * This page displays real-time telemetry data from IoT devices.
 * It uses WebSockets for live updates and Chart.js for visualization.
 * 
 * Key Features:
 * ------------
 * 1. Real-time data updates via WebSocket
 * 2. Interactive charts showing sensor readings over time
 * 3. Device selection to filter data
 * 4. Connection status indicators
 * 5. Historical data loading
 * 
 * Advanced React Concepts:
 * -----------------------
 * 1. useRef: Direct access to DOM elements (for charts)
 * 2. useCallback: Optimize function performance
 * 3. WebSocket management
 * 4. Chart.js integration
 * 5. Real-time data handling
 */

import React, { useState, useEffect, useRef, useCallback } from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';
import { getDevices, getTelemetry, createWebSocket, formatTelemetryValue } from '../services/api';

// Register Chart.js components
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

/**
 * LiveTelemetry Component
 * 
 * Manages real-time telemetry visualization including:
 * - WebSocket connection for live data
 * - Chart rendering and updates
 * - Device selection
 * - Connection status management
 */
function LiveTelemetry() {
  // Component state
  const [devices, setDevices] = useState([]);                    // Available devices
  const [selectedDeviceId, setSelectedDeviceId] = useState(null); // Currently selected device
  const [telemetryData, setTelemetryData] = useState([]);       // Telemetry readings
  const [loading, setLoading] = useState(true);                 // Loading state
  const [error, setError] = useState(null);                     // Error state
  const [wsConnected, setWsConnected] = useState(false);        // WebSocket connection status
  const [lastUpdate, setLastUpdate] = useState(null);           // Last data update time
  
  // Refs for managing WebSocket and chart
  const wsRef = useRef(null);        // WebSocket connection reference
  const chartRef = useRef(null);     // Chart instance reference
  
  // Maximum number of data points to show on chart
  const MAX_DATA_POINTS = 20;

  /**
   * Load available devices from API
   */
  const loadDevices = async () => {
    try {
      setLoading(true);
      setError(null);
      
      const deviceData = await getDevices();
      setDevices(deviceData);
      
      // Auto-select first device if available
      if (deviceData.length > 0 && !selectedDeviceId) {
        setSelectedDeviceId(deviceData[0].id);
      }
      
      console.log(`✅ Loaded ${deviceData.length} devices`);
    } catch (err) {
      console.error('❌ Failed to load devices:', err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  /**
   * Load historical telemetry data for selected device
   */
  const loadTelemetryData = async (deviceId) => {
    if (!deviceId) return;
    
    try {
      setError(null);
      
      const data = await getTelemetry(deviceId, MAX_DATA_POINTS);
      
      // Sort by timestamp (oldest first for chart)
      const sortedData = data.sort((a, b) => new Date(a.timestamp) - new Date(b.timestamp));
      setTelemetryData(sortedData);
      
      console.log(`✅ Loaded ${sortedData.length} telemetry readings for device ${deviceId}`);
    } catch (err) {
      console.error('❌ Failed to load telemetry data:', err);
      setError(err.message);
    }
  };

  /**
   * Handle incoming WebSocket messages
   * This function processes real-time telemetry updates
   */
  const handleWebSocketMessage = useCallback((message) => {
    console.log('📨 WebSocket message received:', message);
    
    if (message.type === 'telemetry_update') {
      const { device_id, data } = message;
      
      // Only process if it's for the currently selected device
      if (device_id === selectedDeviceId) {
        setTelemetryData(prevData => {
          // Add new data point
          const newData = [...prevData, data];
          
          // Keep only the latest MAX_DATA_POINTS
          if (newData.length > MAX_DATA_POINTS) {
            return newData.slice(-MAX_DATA_POINTS);
          }
          
          return newData;
        });
        
        setLastUpdate(new Date());
      }
    } else if (message.type === 'connection_established') {
      console.log('✅ WebSocket connection confirmed');
    }
  }, [selectedDeviceId]);

  /**
   * Establish WebSocket connection
   */
  const connectWebSocket = useCallback(() => {
    // Close existing connection if any
    if (wsRef.current) {
      wsRef.current.close();
    }
    
    // Create new WebSocket connection
    wsRef.current = createWebSocket({
      deviceId: selectedDeviceId,
      onMessage: handleWebSocketMessage,
      onOpen: () => {
        setWsConnected(true);
        console.log('🔌 WebSocket connected');
      },
      onClose: () => {
        setWsConnected(false);
        console.log('🔌 WebSocket disconnected');
      },
      onError: (error) => {
        setWsConnected(false);
        console.error('❌ WebSocket error:', error);
      }
    });
  }, [selectedDeviceId, handleWebSocketMessage]);

  /**
   * Handle device selection change
   */
  const handleDeviceChange = (deviceId) => {
    const newDeviceId = deviceId ? parseInt(deviceId) : null;
    setSelectedDeviceId(newDeviceId);
    setTelemetryData([]); // Clear existing data
    
    if (newDeviceId) {
      loadTelemetryData(newDeviceId);
    }
  };

  /**
   * Get the selected device object
   */
  const selectedDevice = devices.find(device => device.id === selectedDeviceId);

  /**
   * Prepare chart data
   */
  const chartData = {
    labels: telemetryData.map(reading => 
      new Date(reading.timestamp).toLocaleTimeString()
    ),
    datasets: [
      {
        label: selectedDevice ? `${selectedDevice.name} (${selectedDevice.type})` : 'Telemetry',
        data: telemetryData.map(reading => reading.value),
        borderColor: 'rgb(79, 172, 254)',
        backgroundColor: 'rgba(79, 172, 254, 0.1)',
        borderWidth: 3,
        fill: true,
        tension: 0.4, // Smooth curves
        pointBackgroundColor: 'rgb(79, 172, 254)',
        pointBorderColor: 'white',
        pointBorderWidth: 2,
        pointRadius: 6,
        pointHoverRadius: 8,
      },
    ],
  };

  /**
   * Chart configuration options
   */
  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
        labels: {
          font: {
            size: 14,
            weight: 'bold'
          }
        }
      },
      title: {
        display: true,
        text: 'Real-time Telemetry Data',
        font: {
          size: 18,
          weight: 'bold'
        }
      },
      tooltip: {
        mode: 'index',
        intersect: false,
        backgroundColor: 'rgba(0, 0, 0, 0.8)',
        titleColor: 'white',
        bodyColor: 'white',
        callbacks: {
          label: function(context) {
            const value = context.parsed.y;
            const deviceType = selectedDevice?.type || '';
            return `Value: ${formatTelemetryValue(value, deviceType)}`;
          }
        }
      },
    },
    scales: {
      y: {
        beginAtZero: false,
        grid: {
          color: 'rgba(0, 0, 0, 0.1)',
        },
        title: {
          display: true,
          text: selectedDevice ? `${selectedDevice.type} Reading` : 'Value',
          font: {
            size: 14,
            weight: 'bold'
          }
        }
      },
      x: {
        grid: {
          color: 'rgba(0, 0, 0, 0.1)',
        },
        title: {
          display: true,
          text: 'Time',
          font: {
            size: 14,
            weight: 'bold'
          }
        }
      },
    },
    interaction: {
      mode: 'nearest',
      axis: 'x',
      intersect: false
    },
    animation: {
      duration: 750,
      easing: 'easeInOutQuart'
    }
  };

  /**
   * Component lifecycle effects
   */
  
  // Load devices on component mount
  useEffect(() => {
    loadDevices();
  }, []);

  // Load telemetry data when device selection changes
  useEffect(() => {
    if (selectedDeviceId) {
      loadTelemetryData(selectedDeviceId);
    }
  }, [selectedDeviceId]);

  // Manage WebSocket connection
  useEffect(() => {
    if (selectedDeviceId) {
      connectWebSocket();
    }
    
    // Cleanup: close WebSocket when component unmounts or device changes
    return () => {
      if (wsRef.current) {
        wsRef.current.close();
      }
    };
  }, [connectWebSocket, selectedDeviceId]);

  /**
   * Render the component UI
   */
  return (
    <div className="page-container">
      <h1 className="page-title">📊 Live Telemetry Dashboard</h1>
      
      {/* Connection Status */}
      <div style={{ marginBottom: '2rem' }}>
        <div className={`status-indicator ${wsConnected ? 'status-connected' : 'status-disconnected'}`}>
          {wsConnected ? '🟢 Connected' : '🔴 Disconnected'}
        </div>
        {lastUpdate && (
          <span style={{ marginLeft: '1rem', color: '#718096' }}>
            Last update: {lastUpdate.toLocaleTimeString()}
          </span>
        )}
      </div>

      {/* Device Selection */}
      <div className="form-group" style={{ marginBottom: '2rem' }}>
        <label htmlFor="deviceSelect" className="form-label">
          📱 Select Device to Monitor:
        </label>
        <select
          id="deviceSelect"
          value={selectedDeviceId || ''}
          onChange={(e) => handleDeviceChange(e.target.value)}
          className="form-input"
          style={{ maxWidth: '400px' }}
        >
          <option value="">-- Select a device --</option>
          {devices.map((device) => (
            <option key={device.id} value={device.id}>
              {device.name} ({device.type})
            </option>
          ))}
        </select>
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          ❌ {error}
        </div>
      )}

      {/* Loading State */}
      {loading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Loading devices...</p>
        </div>
      )}

      {/* Chart Container */}
      {!loading && selectedDeviceId && (
        <div className="chart-container">
          <div style={{ height: '400px' }}>
            {telemetryData.length > 0 ? (
              <Line
                ref={chartRef}
                data={chartData}
                options={chartOptions}
              />
            ) : (
              <div className="empty-state">
                <div className="empty-state-icon">📈</div>
                <p>No telemetry data available yet.</p>
                <p>Waiting for sensor readings from {selectedDevice?.name}...</p>
              </div>
            )}
          </div>
        </div>
      )}

      {/* No Device Selected */}
      {!loading && !selectedDeviceId && devices.length > 0 && (
        <div className="empty-state">
          <div className="empty-state-icon">📱</div>
          <p>Please select a device to view live telemetry data.</p>
        </div>
      )}

      {/* No Devices Available */}
      {!loading && devices.length === 0 && (
        <div className="empty-state">
          <div className="empty-state-icon">📱</div>
          <p>No devices available for monitoring.</p>
          <p>Add some devices first to see telemetry data!</p>
        </div>
      )}

      {/* Telemetry Data Table */}
      {telemetryData.length > 0 && (
        <div style={{ marginTop: '2rem' }}>
          <h3>📋 Recent Readings</h3>
          <div style={{ 
            background: '#f7fafc', 
            border: '1px solid #e2e8f0', 
            borderRadius: '8px',
            padding: '1rem',
            maxHeight: '300px',
            overflowY: 'auto'
          }}>
            {telemetryData.slice(-10).reverse().map((reading, index) => (
              <div key={reading.id || index} style={{
                display: 'flex',
                justifyContent: 'space-between',
                padding: '0.5rem 0',
                borderBottom: index < 9 ? '1px solid #e2e8f0' : 'none'
              }}>
                <span>
                  {formatTelemetryValue(reading.value, selectedDevice?.type)}
                </span>
                <span style={{ color: '#718096' }}>
                  {new Date(reading.timestamp).toLocaleString()}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default LiveTelemetry;
