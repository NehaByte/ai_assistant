from __future__ import annotations

import logging

from ..config import Settings


class OllamaClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._logger = logging.getLogger(self.__class__.__name__)

    def ask(self, question: str) -> str:
        try:
            import ollama
        except ImportError as exc:
            raise RuntimeError(
                "The 'ollama' package is not installed. Run 'pip install -r requirements.txt'."
            ) from exc

        try:
            response = ollama.chat(
                model=self._settings.ollama_model,
                messages=[
                    {"role": "system", "content": self._settings.system_prompt},
                    {"role": "user", "content": question},
                ],
            )
        except Exception as exc:
            self._logger.exception("Ollama request failed")
            raise RuntimeError(
                "Unable to reach Ollama. Make sure Ollama is running and the model is installed."
            ) from exc

        content = response.get("message", {}).get("content", "").strip()
        if not content:
            raise RuntimeError("Ollama returned an empty response.")

        return content
