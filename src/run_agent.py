import asyncio
from typing import cast
from uuid import uuid4

from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langgraph.graph import MessagesState
from langgraph.graph.state import CompiledStateGraph

from agents.chatbot import chatbot


# agent = cast(CompiledStateGraph, chatbot.compile())

async def main() -> None:
    inputs: MessagesState = {
        "messages": [HumanMessage("Apa saja yang termasuk dalam 7 keajaiban dunia?")]
    }

    result = await chatbot.ainvoke(
        input=inputs, 
        config=RunnableConfig(configurable={"thread_id": str(uuid4())})
    )

    result["messages"][-1].pretty_print()


if __name__=="__main__":
    asyncio.run(main())
