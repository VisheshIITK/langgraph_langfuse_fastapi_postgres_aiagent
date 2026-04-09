import chainlit as cl
from agent.langgraph_agent import LanggraphAgent
from utils.logger_setup import logger

langgraphagent = LanggraphAgent()
@cl.on_chat_start
async def main():
    await cl.Message(content="Hello there").send()

@cl.on_message
async def on_message(message: cl.Message):
    response = f"Hello, you just sent: {message.content}!"
    logger.info("Stream chat inside assistant ui!")
    msg = cl.Message(content="")
    async for chunk in langgraphagent.graph_stream(message.content):
        await msg.stream_token(chunk)
    
    await msg.update()
