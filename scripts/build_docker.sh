#!/bin/bash

# Load environment variables from .env file
source ./.env

# Build the Docker image
docker build -t $env_app_name:$TAG .

echo "Docker image $env_app_name:$TAG built successfully."