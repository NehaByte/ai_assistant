from __future__ import annotations

from ..clients.ollama_client import OllamaClient
from ..config import get_settings


class AssistantService:
    def __init__(self, client: OllamaClient | None = None) -> None:
        settings = get_settings()
        self._client = client or OllamaClient(settings)

    def ask(self, question: str) -> str:
        cleaned_question = question.strip()
        if not cleaned_question:
            raise ValueError("Question cannot be empty.")

        return self._client.ask(cleaned_question)
