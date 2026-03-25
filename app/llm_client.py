"""
llm_client.py
Módulo responsable de la comunicación con la API de Ollama.
Responsabilidad única: enviar prompts y recibir respuestas.
"""

import json
import time
import requests
from typing import Generator

OLLAMA_API_URL = "http://localhost:11434/api/generate"
REQUEST_TIMEOUT = 120  # segundos


class OllamaError(Exception):
    """Excepción personalizada para errores de comunicación con Ollama."""
    pass


class LLMClient:
    """
    Cliente para la API de Ollama.
    Gestiona el historial de conversación y la comunicación HTTP.
    """

    def __init__(self, model: str = "gemma2:2b"):
        self.model = model
        self.history: list[dict] = []

    def set_model(self, model: str) -> None:
        """Cambia el modelo activo y limpia el historial."""
        self.model = model

    def clear_history(self) -> None:
        """Reinicia el historial de conversación."""
        self.history.clear()

    def _build_prompt(self, user_message: str) -> str:
        """Construye el prompt completo incluyendo el historial de mensajes."""
        lines = []
        for entry in self.history:
            role = "Usuario" if entry["role"] == "user" else "Asistente"
            lines.append(f"{role}: {entry['content']}")
        lines.append(f"Usuario: {user_message}")
        lines.append("Asistente:")
        return "\n".join(lines)

    def send_message(self, user_message: str) -> tuple[str, float]:
        """
        Envía un mensaje al modelo y retorna la respuesta junto con el
        tiempo de respuesta en segundos.

        Returns:
            (response_text, elapsed_seconds)

        Raises:
            OllamaError: si la API no está disponible o devuelve error.
        """
        prompt = self._build_prompt(user_message)
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
        }

        start = time.perf_counter()
        try:
            response = requests.post(
                OLLAMA_API_URL,
                json=payload,
                timeout=REQUEST_TIMEOUT,
            )
            response.raise_for_status()
        except requests.exceptions.ConnectionError:
            raise OllamaError(
                "No se pudo conectar a Ollama. "
                "Asegúrate de que el servidor esté corriendo en "
                "http://localhost:11434"
            )
        except requests.exceptions.Timeout:
            raise OllamaError(
                f"La solicitud superó el tiempo límite de {REQUEST_TIMEOUT}s."
            )
        except requests.exceptions.HTTPError as exc:
            raise OllamaError(f"Error HTTP de Ollama: {exc}") from exc

        elapsed = time.perf_counter() - start

        try:
            data = response.json()
            answer = data.get("response", "").strip()
        except (json.JSONDecodeError, KeyError) as exc:
            raise OllamaError(f"Respuesta inesperada de Ollama: {exc}") from exc

        # Guardar en historial solo si la respuesta fue exitosa
        self.history.append({"role": "user", "content": user_message})
        self.history.append({"role": "assistant", "content": answer})

        return answer, elapsed
