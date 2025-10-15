#!/bin/bash
# Test runner script for Flask application

echo "Building test container..."
docker build -f Dockerfile.test -t flask-app-tests . -q

if [ $? -ne 0 ]; then
    echo "Failed to build test container"
    exit 1
fi

echo "Running tests..."
docker run --network host flask-app-tests
