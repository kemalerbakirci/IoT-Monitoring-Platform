/**
 * Device List Page Component
 * =========================
 * 
 * This page allows users to:
 * - View all registered IoT devices
 * - Add new devices to the system
 * - See device information like name, type, and ID
 * 
 * Key React Concepts Used:
 * -----------------------
 * 1. useState: Manage component state (devices list, form data)
 * 2. useEffect: Handle side effects (loading data when component mounts)
 * 3. Event Handlers: Respond to user interactions (form submission)
 * 4. Conditional Rendering: Show different UI based on state
 * 5. Lists and Keys: Render arrays of data efficiently
 */

import React, { useState, useEffect } from 'react';
import { getDevices, createDevice } from '../services/api';

/**
 * DeviceList Component
 * 
 * Manages the device list page functionality including:
 * - Loading and displaying devices
 * - Adding new devices
 * - Handling loading and error states
 */
function DeviceList() {
  // State management using React hooks
  const [devices, setDevices] = useState([]);           // List of devices
  const [loading, setLoading] = useState(true);         // Loading state
  const [error, setError] = useState(null);             // Error state
  const [newDevice, setNewDevice] = useState({          // New device form data
    name: '',
    type: ''
  });
  const [isSubmitting, setIsSubmitting] = useState(false); // Form submission state

  /**
   * Load devices from the API
   * This function fetches all devices and updates the component state
   */
  const loadDevices = async () => {
    try {
      setLoading(true);
      setError(null);
      
      // Fetch devices from API
      const deviceData = await getDevices();
      setDevices(deviceData);
      
      console.log(`✅ Loaded ${deviceData.length} devices`);
    } catch (err) {
      console.error('❌ Failed to load devices:', err);
      setError(err.message || 'Failed to load devices');
    } finally {
      setLoading(false);
    }
  };

  /**
   * Handle form input changes
   * Updates the newDevice state when user types in form fields
   * 
   * @param {Event} e - Input change event
   */
  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setNewDevice(prev => ({
      ...prev,           // Keep existing values
      [name]: value      // Update the changed field
    }));
  };

  /**
   * Handle form submission
   * Creates a new device and refreshes the device list
   * 
   * @param {Event} e - Form submission event
   */
  const handleSubmit = async (e) => {
    e.preventDefault(); // Prevent default form submission
    
    // Validate form data
    if (!newDevice.name.trim() || !newDevice.type.trim()) {
      setError('Please fill in both device name and type');
      return;
    }
    
    try {
      setIsSubmitting(true);
      setError(null);
      
      // Create new device
      const createdDevice = await createDevice({
        name: newDevice.name.trim(),
        type: newDevice.type.trim()
      });
      
      console.log('✅ Device created:', createdDevice);
      
      // Reset form
      setNewDevice({ name: '', type: '' });
      
      // Reload devices to show the new one
      await loadDevices();
      
    } catch (err) {
      console.error('❌ Failed to create device:', err);
      setError(err.message || 'Failed to create device');
    } finally {
      setIsSubmitting(false);
    }
  };

  /**
   * Load devices when component mounts
   * useEffect with empty dependency array runs once when component is first rendered
   */
  useEffect(() => {
    loadDevices();
  }, []); // Empty dependency array = run once on mount

  /**
   * Render the component UI
   */
  return (
    <div className="page-container">
      <h1 className="page-title">📱 IoT Devices</h1>
      
      {/* Add New Device Form */}
      <form onSubmit={handleSubmit} className="device-form">
        <h2>➕ Add New Device</h2>
        
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="deviceName" className="form-label">
              Device Name
            </label>
            <input
              type="text"
              id="deviceName"
              name="name"
              value={newDevice.name}
              onChange={handleInputChange}
              placeholder="e.g., Living Room Temperature Sensor"
              className="form-input"
              disabled={isSubmitting}
            />
          </div>
          
          <div className="form-group">
            <label htmlFor="deviceType" className="form-label">
              Device Type
            </label>
            <input
              type="text"
              id="deviceType"
              name="type"
              value={newDevice.type}
              placeholder="e.g., Temperature Sensor"
              onChange={handleInputChange}
              className="form-input"
              disabled={isSubmitting}
            />
          </div>
          
          <button
            type="submit"
            className="btn btn-primary"
            disabled={isSubmitting}
          >
            {isSubmitting ? '⏳ Adding...' : '➕ Add Device'}
          </button>
        </div>
      </form>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          ❌ {error}
          <button 
            onClick={loadDevices}
            className="btn btn-secondary"
            style={{ marginLeft: '1rem' }}
          >
            🔄 Retry
          </button>
        </div>
      )}

      {/* Loading State */}
      {loading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Loading devices...</p>
        </div>
      )}

      {/* Device List */}
      {!loading && !error && (
        <div>
          <h2>📋 Registered Devices ({devices.length})</h2>
          
          {devices.length === 0 ? (
            // Empty state when no devices exist
            <div className="empty-state">
              <div className="empty-state-icon">📱</div>
              <p>No devices registered yet.</p>
              <p>Add your first IoT device using the form above!</p>
            </div>
          ) : (
            // Device list when devices exist
            <div className="device-list">
              {devices.map((device) => (
                <div key={device.id} className="device-card">
                  <div className="device-name">
                    🏷️ {device.name}
                  </div>
                  <div className="device-type">
                    🔧 Type: {device.type}
                  </div>
                  <div className="device-id">
                    🆔 ID: {device.id}
                  </div>
                  <div className="device-id">
                    📅 Added: {new Date(device.created_at).toLocaleDateString()}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default DeviceList;
