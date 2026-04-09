import os
from fastapi import FastAPI, APIRouter
from utils.logger_setup import logger
from apis.api import all_routers
from dotenv import load_dotenv
from langfuse import get_client
from chainlit.utils import mount_chainlit

load_dotenv()

app = FastAPI(title=os.environ.get("APP_NAME", "LangGraph Agent API"))

app.include_router(all_routers)
langfuse = get_client()

# Verify connection
if langfuse.auth_check():
    logger.info("Langfuse client is authenticated and ready!")
else:
    logger.error("Authentication failed. Please check your credentials and host.")


mount_chainlit(app=app, target="src/assistant_ui/ui.py", path="/assistant")