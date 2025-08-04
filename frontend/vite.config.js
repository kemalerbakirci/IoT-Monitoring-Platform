/**
 * Vite Configuration for IoT Monitoring Platform Frontend
 * ======================================================
 * 
 * Vite is a fast build tool for modern web development.
 * This configuration optimizes our React application for development and production.
 * 
 * Key Features Configured:
 * -----------------------
 * 1. React plugin for JSX and React features
 * 2. Development server settings
 * 3. Build optimizations
 * 4. Asset handling
 */

import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Vite configuration
export default defineConfig({
  // Plugins to use
  plugins: [
    react({
      // Enable React Fast Refresh for better development experience
      fastRefresh: true,
      // Include JSX runtime for modern React
      jsxRuntime: 'automatic'
    })
  ],
  
  // Development server configuration
  server: {
    port: 3000,           // Run on port 3000
    host: true,           // Allow access from network
    open: true,           // Automatically open browser
    cors: true,           // Enable CORS for API calls
    
    // Proxy API calls to backend during development
    proxy: {
      '/api': {
        target: 'http://localhost:8001',
        changeOrigin: true,
        secure: false,
        rewrite: (path) => path.replace(/^\/api/, '')
      }
    }
  },
  
  // Build configuration
  build: {
    outDir: 'dist',                    // Output directory
    sourcemap: true,                   // Generate source maps
    minify: 'terser',                 // Use Terser for minification
    target: 'es2020',                 // Target modern browsers
    
    // Chunk splitting for better caching
    rollupOptions: {
      output: {
        manualChunks: {
          // Separate vendor chunks for better caching
          vendor: ['react', 'react-dom'],
          router: ['react-router-dom'],
          charts: ['chart.js', 'react-chartjs-2'],
          utils: ['axios']
        }
      }
    },
    
    // Build performance optimizations
    chunkSizeWarningLimit: 1000,      // Increase warning limit
    assetsDir: 'assets',              // Assets directory
    
    // CSS optimization
    cssCodeSplit: true,               // Split CSS into chunks
    cssMinify: true                   // Minify CSS
  },
  
  // Asset optimization
  assetsInclude: [
    '**/*.svg',
    '**/*.png',
    '**/*.jpg',
    '**/*.jpeg',
    '**/*.gif',
    '**/*.webp'
  ],
  
  // Environment variables prefix
  envPrefix: 'VITE_',
  
  // Preview server configuration (for production preview)
  preview: {
    port: 3000,
    host: true,
    open: true
  },
  
  // CSS processing
  css: {
    devSourcemap: true,               // CSS source maps in development
    modules: {
      localsConvention: 'camelCase'   // CSS modules naming convention
    }
  },
  
  // Dependency optimization
  optimizeDeps: {
    include: [
      'react',
      'react-dom',
      'react-router-dom',
      'axios',
      'chart.js',
      'react-chartjs-2'
    ]
  },
  
  // Define global constants
  define: {
    __APP_VERSION__: JSON.stringify(process.env.npm_package_version || '1.0.0'),
    __BUILD_TIME__: JSON.stringify(new Date().toISOString())
  }
})
