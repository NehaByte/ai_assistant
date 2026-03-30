from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import os


@dataclass(frozen=True)
class Settings:
    app_name: str
    app_icon: str
    ollama_model: str
    assistant_role: str
    system_prompt: str


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings(
        app_name=os.getenv("APP_NAME", "Local AI Assistant"),
        app_icon=os.getenv("APP_ICON", "💻"),
        ollama_model=os.getenv("OLLAMA_MODEL", "llama3"),
        assistant_role=os.getenv("ASSISTANT_ROLE", "Windows Server expert"),
        system_prompt=os.getenv(
            "SYSTEM_PROMPT",
            "You are a Windows Server expert. Give step-by-step troubleshooting.",
        ),
    )
