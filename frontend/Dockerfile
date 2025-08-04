# Dockerfile for React Frontend
# This builds a production-ready React application

# Use Node.js as base image for building the React app
FROM node:18-alpine as build

# Set working directory inside the container
WORKDIR /app

# Copy package files first (for better Docker layer caching)
COPY package*.json ./

# Install dependencies
# Use npm install to get all dependencies including devDependencies needed for building
RUN npm install

# Copy source code
COPY . .

# Build the React application for production
# This creates optimized static files in the 'dist' directory
RUN npm run build

# Production stage - use nginx to serve the built React app
FROM nginx:alpine

# Copy built React app from build stage to nginx
COPY --from=build /app/dist /usr/share/nginx/html

# Copy custom nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf

# Expose port 3000 (instead of default 80)
EXPOSE 3000

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
