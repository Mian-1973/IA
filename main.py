"""
main.py
Punto de entrada de la aplicación Ollama Chat Client.
Ejecutar con: python main.py
"""

from app.ui import ChatApp


def main() -> None:
    app = ChatApp()
    app.mainloop()


if __name__ == "__main__":
    main()
