/**
 * Main Application Component for IoT Monitoring Platform
 * ===================================================
 * 
 * This is the root component of our React application.
 * It sets up routing and the overall application structure.
 * 
 * Key React Concepts for Beginners:
 * --------------------------------
 * 1. Components: Reusable pieces of UI (like LEGO blocks)
 * 2. JSX: HTML-like syntax for describing UI
 * 3. Routing: Navigation between different pages
 * 4. State: Data that can change over time
 * 5. Props: Data passed from parent to child components
 */

import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import DeviceList from './pages/DeviceList';
import LiveTelemetry from './pages/LiveTelemetry';
import './App.css';

/**
 * Main App Component
 * 
 * This component:
 * - Sets up routing for different pages
 * - Provides a navigation menu
 * - Wraps the entire application
 */
function App() {
  return (
    <Router>
      <div className="app">
        {/* Navigation Header */}
        <header className="app-header">
          <h1>🌐 IoT Monitoring Platform</h1>
          <nav className="nav-menu">
            <Link to="/" className="nav-link">
              📱 Devices
            </Link>
            <Link to="/telemetry" className="nav-link">
              📊 Live Telemetry
            </Link>
          </nav>
        </header>

        {/* Main Content Area */}
        <main className="app-main">
          <Routes>
            {/* 
              Route Configuration:
              - "/" shows the device list page
              - "/telemetry" shows the live telemetry page
            */}
            <Route path="/" element={<DeviceList />} />
            <Route path="/telemetry" element={<LiveTelemetry />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer className="app-footer">
          <p>IoT Monitoring Platform v1.0.0 - Built with React & FastAPI</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
