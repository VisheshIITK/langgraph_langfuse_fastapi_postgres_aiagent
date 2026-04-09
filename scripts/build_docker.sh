#!/bin/bash

# Load environment variables from .env file
source ./.env

# Build the Docker image
docker build -t $APP_NAME:$TAG .

echo "Docker image $APP_NAME:$TAG built successfully."