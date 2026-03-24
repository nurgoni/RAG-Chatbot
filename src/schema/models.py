from enum import StrEnum
from typing import TypeAlias


class OllamaModelName(StrEnum):
    """
    https://ollama.com/search
    """
    QWEN_LATEST = "qwen3.5:latest"


AllModelEnum: TypeAlias = (OllamaModelName)
