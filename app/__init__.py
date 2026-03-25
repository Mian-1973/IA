"""
app/__init__.py
Paquete principal de la aplicación Ollama Chat Client.
"""

from app.llm_client import LLMClient, OllamaError
from app.ui import ChatApp

__all__ = ["ChatApp", "LLMClient", "OllamaError"]
