from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from collections.abc import AsyncIterable
from agent.langgraph_agent import LanggraphAgent
from utils.logger_setup import logger

router = APIRouter()

langgraphagent = LanggraphAgent()

@router.get("/chat/response/{user_message}", tags=["chat"])
async def chat_with_agent(user_message: str):
    logger.info(f"API /chat/response/ Received user message: {user_message}")
    messages = langgraphagent.graph_invoke(user_message)
    return messages

@router.get("/chat/stream/{user_message}", tags=["chat"], response_class=StreamingResponse)
async def chat_with_agent(user_message: str)-> AsyncIterable[str]:
    logger.info(f"API /chat/stream/ Received user message: {user_message}")
    async for chunk in langgraphagent.graph_stream(user_message):
        yield chunk