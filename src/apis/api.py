import os
from fastapi import APIRouter
from utils.logger_setup import logger
from apis.chat import router as chat_router

all_routers = APIRouter()

all_routers.include_router(chat_router, prefix="/chat", tags=["chat"])

@all_routers.get("/")
async def root():
    """Root endpoint returning basic API information."""
    logger.info("root_endpoint_called")
    return {
        "name": os.environ.get("APP_NAME", "LangGraph Agent API"),
        "version": os.environ.get("APP_VERSION", "0.1.0"),
        "status": "healthy",
        "environment": os.environ.get("ENVIRONMENT", "development"),
    }