from functools import cache
from typing import TypeAlias

from schema.models import AllModelEnum, OllamaModelName
from core.settings import settings

from langchain_ollama import ChatOllama


# list model dari 
_MODEL_TABLE = (
    {m: m.value for m in OllamaModelName}
)

_MODEL_REVERSE = {m.value: m for m in OllamaModelName}

# type of return model
ModelOutput: TypeAlias = (
    ChatOllama
)

@cache
def get_model(model_name: AllModelEnum, /) -> ModelOutput:
    """
    
    """
    model = _MODEL_TABLE.get(model_name)

    if isinstance(model_name, str) and not isinstance(model_name, OllamaModelName):
        model_name = _MODEL_REVERSE.get(model_name)
        if model_name is None:
            raise ValueError(
                f"Unsupported model: {model_name}. "
                f"Available: {list(_MODEL_REVERSE.keys())}"
            )

    if model_name in OllamaModelName:
        chat_ollama = ChatOllama(
            model=settings.OLLAMA_MODEL,
            temperature=0.5
        )
        return chat_ollama
    
    raise ValueError(f"unsupported model: {model_name}")
