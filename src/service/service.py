from typing import Any
from uuid import UUID, uuid4

from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI, APIRouter

from agents.chatbot import chatbot
from core.settings import settings
from memory import initialize_database, initialize_store
from schema.schema import (
    ChatHistory,
    ChatHistoryInput,
    ChatMessage,
    FeedBack,
    FeedbackResponse,
    ServiceMetadata,
    StreamInput,
    UserInput
)

from langsmith import uuid7
from langgraph.types import Command, Interrupt


def custom_generate_unique_id(route: APIRouter) -> str:
    """
    
    """
    return route.name


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    
    """
    try:
        # initialize checkpointer (for short term memory)
        # initialize store (for long term memory)
        async with initialize_database() as saver, initialize_store() as store:
            
            if hasattr(saver, "setup"):
                await saver.setup()
            if hasattr(store, "setup"):
                await store.setup()

            chatbot.checkpointer = saver
            chatbot.store = store

            yield

    except Exception as e:
        raise

app = FastAPI(
    lifespan=lifespan,
    generate_unique_id_function=custom_generate_unique_id
)
router = APIRouter()


@router.get("/info")
async def info() -> ServiceMetadata:
    """
    
    """
    

async def _handle_input(
    user_input: UserInput,
    agent: AgentGraph
) -> tuple[dict[str, Any], UUID]:
    """
    
    """
    run_id = uuid7()
    thread_id = user_input.thread_id or str(uuid4())
    user_id = user_input.user_id or str(uuid4())

    configurable = {
        "thread_id": thread_id,
        "user_id": user_id
    }
    if user_input.model is not None:
        configurable["model"] = user_input.model

    # callbacks: list[Any] = []
    # if settings.LANGFUSE_TRACING:
    #     langfuse_handler = Call

    if user_input.agent_config:

        reserved_keys = {"thread_id", "user_id", "model"}
        if overlap := reserved_keys & user_input.agent_config.keys():
            raise 

        configurable.update(user_input.agent_config)

    config = RunnableConfig(
        configurable=configurable,
        run_id=run_id,
        callbacks=callbacks
    )

    state = 
