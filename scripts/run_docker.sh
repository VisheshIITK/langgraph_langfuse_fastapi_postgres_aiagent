#!/bin/bash

# Load environment variables from .env file
source ./.env

IMAGE_NAME="${env_app_name}:${TAG}"

case $1 in 
    start)
        if docker ps -a | grep "${APP_NAME}"; then
            echo "Container already exists, deleting ${APP_NAME}."
            docker rm -f ${APP_NAME}
        fi
        echo "Starting container ${APP_NAME}..."

        docker run \
            -d \
            --name ${APP_NAME} \
            --env-file ./.env \
            -e TZ=Asia/Kolkata \
            -p 8000:8000 \
            -v $(pwd)/logs:/workspace/logs \
            -v $(pwd)/configs:/workspace/configs \
            "${IMAGE_NAME}"
        
        echo "Started the container ${APP_NAME}..."
    ;;
    stop)
        if ! docker ps -a | grep "${APP_NAME}"; then
            echo "Container ${APP_NAME} already stopped."
            exit 1
        else 
            echo "Stopping container ${APP_NAME}..."
            docker rm -f ${APP_NAME}
        fi
    ;;
    check)
        if ! docker ps -a | grep "${APP_NAME}"; then
            echo "Container ${APP_NAME} is not running."
            exit 1
        else
            echo "Container ${APP_NAME} is running."
        fi
    ;;
    *)
        echo "******************************************************"
        echo "Usage: $0 {start|stop|check}"
        echo "******************************************************"
        exit 1
    ;;
esac