/**
 * Main Entry Point for React Application
 * =====================================
 * 
 * This file is the entry point for our React application.
 * It sets up the React root and renders our main App component.
 * 
 * Key Concepts for Beginners:
 * ---------------------------
 * 1. React.StrictMode: Helps catch bugs during development
 * 2. createRoot: Modern way to render React apps (React 18+)
 * 3. DOM Mounting: Connecting React to a specific HTML element
 */

import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'

/**
 * Create and render the React application
 * 
 * Steps:
 * 1. Find the 'root' element in the HTML
 * 2. Create a React root from that element
 * 3. Render our App component inside StrictMode
 */

// Get the root DOM element where our React app will be mounted
const rootElement = document.getElementById('root')

// Create a React root using the modern createRoot API
const root = ReactDOM.createRoot(rootElement)

// Render the application
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
)
