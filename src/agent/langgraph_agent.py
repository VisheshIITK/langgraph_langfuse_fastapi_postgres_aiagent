import os
from langchain_core.messages import HumanMessage, SystemMessage, RemoveMessage
from langchain_openai import ChatOpenAI

from langgraph.graph import START, END, StateGraph, MessagesState
from langgraph.prebuilt import tools_condition, ToolNode
from agent.tools.math_tools import add, multiply, divide

from typing_extensions import Literal
from utils.logger_setup import logger
from utils.config_loader import get_config

from langfuse.langchain import CallbackHandler
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from psycopg_pool import AsyncConnectionPool

# @dataclass
# class Context:
#     user_id: str
#     thread_id: str
#     session_id: str

class State(MessagesState):
    summary: str

class LanggraphAgent:
    def __init__(self):
        self.langfuse_handler = CallbackHandler()
        self.agent_config = get_config("configs/agent_config.toml")
        
        self.tools = [add, multiply, divide]
        self.sys_msg = SystemMessage(content=self.agent_config["langgraph_agent"]["system_prompt"])
        self._create_db_conn_string()
        logger.info("Langgraph agent initialized")
        # Build graph upon initialization
        # self.graph = self._graph_builder()

    def _create_db_conn_string(self):
        general_config = get_config("configs/general_config.toml")
        db_config = general_config['db_config']

        db_user = os.getenv(db_config['db_user'])
        db_password = os.getenv(db_config['db_password'])
        db_netloc = os.getenv(db_config['db_netloc'])
        db_port = os.getenv(db_config['db_port'])
        db_name = os.getenv(db_config['db_name'])

        self.DB_URI = f"postgresql://{db_user}:{db_password}@{db_netloc}:{db_port}/{db_name}"

    def _node_assistant(self, state: State):
        summary = state.get("summary", "")

        if summary:
            system_message = f"Summary of conversation earlier: {summary}"

            messages = [SystemMessage(content=system_message)]+state["messages"]
        else:
            messages = state["messages"]

        # return {"messages": }
        return {"messages": [self.llm.invoke(messages)]}
    
    def _node_summarize_conversation(self, state: State):
        summary = state.get("summary", "")

        if summary:
            summary_message = (f"This is summary of the conversation to date: {summary}\n\n"
                               "Extend the summary by taking into account the new messages above:")
            
        else:
            summary_message = "Create a summary of the conversation above."

        messages = state["messages"] + [HumanMessage(content=summary_message)]
        response = self.llm.invoke(messages)

        delete_messsages = [RemoveMessage(id=m.id) for m in state["messages"][:-2]]
        return {"summary": response.content, "messages": delete_messsages}
    
    def _node_should_continue(self, state: State):
        messages = state["messages"]

        if len(messages) > 5:
            return "summarize_conversation"

        return END            

    def _bind_tools_to_llm(self, llm):
        self.llm_with_tools = llm.bind_tools(self.tools)
        
    def _graph_builder(self, checkpointer):
        self.llm = ChatOpenAI(model="gpt-4o-mini")
        # self._bind_tools_to_llm(llm)

        # Build graph
        builder = StateGraph(State)
        builder.add_node("assistant", self._node_assistant)
        builder.add_node("summarize_conversation", self._node_summarize_conversation)
        # builder.add_node("tools", ToolNode(self.tools))

        builder.add_edge(START, "assistant")
        builder.add_conditional_edges(
            "assistant",
            # If the latest message (result) from assistant is a tool call -> tools_condition routes to tools
            # If the latest message (result) from assistant is a not a tool call -> tools_condition routes to END
            self._node_should_continue
        )
        builder.add_edge("summarize_conversation", END)
        # builder.add_edge("tools", "assistant")

        # Compile graph
        graph = builder.compile(checkpointer=checkpointer)
        return graph
    
    def graph_invoke(self, user_message: str):
        with PostgresSaver.from_conn_string(self.DB_URI) as checkpointer:

            graph = self._graph_builder(checkpointer=checkpointer)

            config = {"configurable": {"thread_id": "1"}, "callbacks": [self.langfuse_handler]}
            # Invoke
            output_message = ''
            messages = [HumanMessage(content=user_message)]
            messages = graph.invoke({"messages": messages}, config=config)
            for m in messages["messages"]:
                output_message += f"{m.type}: {m.content} "
            
            return output_message

    async def graph_stream(self, user_message: str):
        async with AsyncConnectionPool(conninfo=self.DB_URI, max_size=20, kwargs={"autocommit": True}) as pool:
            checkpointer = AsyncPostgresSaver(pool)
            await checkpointer.setup()

            graph = self._graph_builder(checkpointer=checkpointer)
        

            config = {"configurable": {"thread_id": "1"}, "callbacks": [self.langfuse_handler]}
            node_to_stream = "assistant"
            input_message = HumanMessage(content=user_message)
            async for event in graph.astream_events({"messages": [input_message]}, version="v1", config=config):
                # Get chat model tokens from a particular node 
                if event["event"] == "on_chat_model_stream" and event['metadata'].get('langgraph_node','') == node_to_stream:
                    data = event["data"]
                    yield data["chunk"].content


# if __name__=="__main__":
#     langgraphagent = LanggraphAgent()
#     # Show the agent
#     from IPython.display import Image, display
#     display(Image(langgraphagent.graph.get_graph(xray=True).draw_mermaid_png()))