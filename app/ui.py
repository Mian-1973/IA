"""
ui.py
Módulo responsable de toda la interfaz gráfica con Tkinter.
Responsabilidad única: presentación y manejo de eventos de usuario.
"""

import threading
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

from app.llm_client import LLMClient, OllamaError

# ──────────────────────────────────────────────
# Paleta de colores y fuentes
# ──────────────────────────────────────────────
COLORS = {
    "bg":           "#1e1e2e",   # fondo principal
    "surface":      "#2a2a3e",   # superficies elevadas
    "border":       "#3a3a5c",   # bordes sutiles
    "accent":       "#7c6af7",   # violeta acento
    "accent_hover": "#9b8df8",   # acento hover
    "user_bubble":  "#2d3a6b",   # burbuja usuario
    "bot_bubble":   "#2a3a2a",   # burbuja asistente
    "text":         "#cdd6f4",   # texto principal
    "text_muted":   "#6c7086",   # texto secundario
    "text_user":    "#89b4fa",   # texto del usuario
    "text_bot":     "#a6e3a1",   # texto del asistente
    "error":        "#f38ba8",   # rojo error
    "warning":      "#f9e2af",   # amarillo advertencia
    "entry_bg":     "#313244",   # fondo input
    "send_btn":     "#7c6af7",   # botón enviar
    "clear_btn":    "#45475a",   # botón limpiar
}

FONTS = {
    "title":    ("Segoe UI", 13, "bold"),
    "label":    ("Segoe UI", 10),
    "label_sm": ("Segoe UI", 9),
    "chat":     ("Consolas", 10),
    "entry":    ("Segoe UI", 11),
    "btn":      ("Segoe UI", 10, "bold"),
    "meta":     ("Segoe UI", 8),
}

MODELS = ["gemma2:2b", "llama3.2:3b", "llama3.1:8b"]


class ChatApp(tk.Tk):
    """
    Ventana principal de la aplicación de chat con Ollama.
    Coordina la UI y delega la lógica al LLMClient.
    """

    def __init__(self):
        super().__init__()
        self.title("Ollama Chat Client")
        self.geometry("820x680")
        self.minsize(600, 500)
        self.configure(bg=COLORS["bg"])
        self.resizable(True, True)

        self.client = LLMClient(model=MODELS[0])
        self._is_loading = False

        self._build_ui()
        self._bind_shortcuts()

    # ──────────────────────────────────────────
    # Construcción de UI
    # ──────────────────────────────────────────

    def _build_ui(self) -> None:
        self._build_header()
        self._build_chat_area()
        self._build_input_area()

    def _build_header(self) -> None:
        header = tk.Frame(self, bg=COLORS["surface"], pady=10)
        header.pack(fill=tk.X, padx=0, pady=(0, 2))

        # Título
        tk.Label(
            header,
            text="🤖  Ollama Chat",
            font=FONTS["title"],
            fg=COLORS["accent"],
            bg=COLORS["surface"],
        ).pack(side=tk.LEFT, padx=18)

        # Controles lado derecho
        controls = tk.Frame(header, bg=COLORS["surface"])
        controls.pack(side=tk.RIGHT, padx=18)

        tk.Label(
            controls,
            text="Modelo:",
            font=FONTS["label"],
            fg=COLORS["text_muted"],
            bg=COLORS["surface"],
        ).pack(side=tk.LEFT, padx=(0, 6))

        self._model_var = tk.StringVar(value=MODELS[0])
        model_cb = ttk.Combobox(
            controls,
            textvariable=self._model_var,
            values=MODELS,
            state="readonly",
            width=16,
            font=FONTS["label"],
        )
        model_cb.pack(side=tk.LEFT, padx=(0, 14))
        model_cb.bind("<<ComboboxSelected>>", self._on_model_change)

        self._style_combobox()

        clear_btn = tk.Button(
            controls,
            text="🗑  Limpiar",
            font=FONTS["btn"],
            bg=COLORS["clear_btn"],
            fg=COLORS["text"],
            activebackground=COLORS["border"],
            activeforeground=COLORS["text"],
            relief=tk.FLAT,
            padx=10,
            pady=4,
            cursor="hand2",
            command=self._on_clear,
        )
        clear_btn.pack(side=tk.LEFT)

    def _build_chat_area(self) -> None:
        container = tk.Frame(self, bg=COLORS["bg"])
        container.pack(fill=tk.BOTH, expand=True, padx=12, pady=(8, 4))

        self._chat_text = scrolledtext.ScrolledText(
            container,
            state=tk.DISABLED,
            wrap=tk.WORD,
            font=FONTS["chat"],
            bg=COLORS["surface"],
            fg=COLORS["text"],
            relief=tk.FLAT,
            bd=0,
            padx=14,
            pady=12,
            selectbackground=COLORS["accent"],
            spacing1=2,
            spacing3=2,
        )
        self._chat_text.pack(fill=tk.BOTH, expand=True)

        # Configurar tags de texto
        self._chat_text.tag_configure(
            "user_name",
            foreground=COLORS["text_user"],
            font=("Segoe UI", 9, "bold"),
        )
        self._chat_text.tag_configure(
            "user_msg",
            foreground=COLORS["text"],
            lmargin1=16,
            lmargin2=16,
        )
        self._chat_text.tag_configure(
            "bot_name",
            foreground=COLORS["text_bot"],
            font=("Segoe UI", 9, "bold"),
        )
        self._chat_text.tag_configure(
            "bot_msg",
            foreground=COLORS["text"],
            lmargin1=16,
            lmargin2=16,
        )
        self._chat_text.tag_configure(
            "meta",
            foreground=COLORS["text_muted"],
            font=FONTS["meta"],
            lmargin1=16,
        )
        self._chat_text.tag_configure(
            "error_msg",
            foreground=COLORS["error"],
            font=("Segoe UI", 10, "italic"),
            lmargin1=16,
        )
        self._chat_text.tag_configure(
            "separator",
            foreground=COLORS["border"],
        )
        self._chat_text.tag_configure(
            "loading",
            foreground=COLORS["warning"],
            font=("Segoe UI", 10, "italic"),
            lmargin1=16,
        )

        # Mensaje de bienvenida
        self._append_welcome()

    def _build_input_area(self) -> None:
        input_frame = tk.Frame(self, bg=COLORS["surface"], pady=10)
        input_frame.pack(fill=tk.X, padx=12, pady=(4, 10))

        inner = tk.Frame(input_frame, bg=COLORS["surface"])
        inner.pack(fill=tk.X, padx=10)

        self._entry = tk.Text(
            inner,
            height=3,
            font=FONTS["entry"],
            bg=COLORS["entry_bg"],
            fg=COLORS["text"],
            insertbackground=COLORS["accent"],
            relief=tk.FLAT,
            bd=6,
            wrap=tk.WORD,
            padx=8,
            pady=6,
        )
        self._entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))

        self._send_btn = tk.Button(
            inner,
            text="Enviar ▶",
            font=FONTS["btn"],
            bg=COLORS["send_btn"],
            fg="#ffffff",
            activebackground=COLORS["accent_hover"],
            activeforeground="#ffffff",
            relief=tk.FLAT,
            width=10,
            pady=6,
            cursor="hand2",
            command=self._on_send,
        )
        self._send_btn.pack(side=tk.LEFT)

        # Hint debajo del input
        self._status_var = tk.StringVar(value="↵ Enter para enviar  •  Shift+Enter nueva línea")
        tk.Label(
            input_frame,
            textvariable=self._status_var,
            font=FONTS["meta"],
            fg=COLORS["text_muted"],
            bg=COLORS["surface"],
        ).pack(pady=(4, 0))

    def _style_combobox(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "TCombobox",
            fieldbackground=COLORS["entry_bg"],
            background=COLORS["surface"],
            foreground=COLORS["text"],
            selectbackground=COLORS["accent"],
            bordercolor=COLORS["border"],
            arrowcolor=COLORS["accent"],
        )
        style.map("TCombobox", fieldbackground=[("readonly", COLORS["entry_bg"])])

    # ──────────────────────────────────────────
    # Atajos de teclado
    # ──────────────────────────────────────────

    def _bind_shortcuts(self) -> None:
        self._entry.bind("<Return>", self._on_enter_key)
        self._entry.bind("<Shift-Return>", lambda e: None)  # permitir nueva línea

    def _on_enter_key(self, event) -> str:
        self._on_send()
        return "break"  # evita que Tkinter añada el salto de línea

    # ──────────────────────────────────────────
    # Handlers de eventos
    # ──────────────────────────────────────────

    def _on_model_change(self, _event=None) -> None:
        new_model = self._model_var.get()
        self.client.set_model(new_model)
        self._append_system_note(f"Modelo cambiado a: {new_model}")

    def _on_clear(self) -> None:
        if messagebox.askyesno(
            "Limpiar historial",
            "¿Borrar todo el historial de chat?",
            parent=self,
        ):
            self.client.clear_history()
            self._clear_chat()
            self._append_welcome()

    def _on_send(self) -> None:
        if self._is_loading:
            return
        message = self._entry.get("1.0", tk.END).strip()
        if not message:
            return

        self._entry.delete("1.0", tk.END)
        self._append_user_message(message)
        self._set_loading(True)

        thread = threading.Thread(
            target=self._fetch_response,
            args=(message,),
            daemon=True,
        )
        thread.start()

    # ──────────────────────────────────────────
    # Lógica de comunicación (hilo secundario)
    # ──────────────────────────────────────────

    def _fetch_response(self, message: str) -> None:
        try:
            answer, elapsed = self.client.send_message(message)
            self.after(0, self._on_response_received, answer, elapsed)
        except OllamaError as exc:
            self.after(0, self._on_response_error, str(exc))

    def _on_response_received(self, answer: str, elapsed: float) -> None:
        self._set_loading(False)
        self._append_bot_message(answer, elapsed)

    def _on_response_error(self, error_msg: str) -> None:
        self._set_loading(False)
        self._remove_loading_indicator()
        self._write(f"⚠  Error: {error_msg}\n\n", "error_msg")

    # ──────────────────────────────────────────
    # Helpers de escritura en el chat
    # ──────────────────────────────────────────

    def _write(self, text: str, tag: str = "") -> None:
        self._chat_text.configure(state=tk.NORMAL)
        if tag:
            self._chat_text.insert(tk.END, text, tag)
        else:
            self._chat_text.insert(tk.END, text)
        self._chat_text.configure(state=tk.DISABLED)
        self._chat_text.see(tk.END)

    def _append_welcome(self) -> None:
        self._write("━" * 56 + "\n", "separator")
        self._write(
            f"  Bienvenido a Ollama Chat Client\n"
            f"  Modelo activo: {self.client.model}\n",
            "meta",
        )
        self._write("━" * 56 + "\n\n", "separator")

    def _append_system_note(self, note: str) -> None:
        self._write(f"  ℹ  {note}\n\n", "meta")

    def _append_user_message(self, message: str) -> None:
        self._write("👤 Tú\n", "user_name")
        self._write(f"{message}\n\n", "user_msg")

    def _append_bot_message(self, answer: str, elapsed: float) -> None:
        self._remove_loading_indicator()
        model = self.client.model
        self._write(f"🤖 {model}\n", "bot_name")
        self._write(f"{answer}\n", "bot_msg")
        self._write(f"  ⏱  {elapsed:.2f}s\n\n", "meta")

    def _set_loading(self, loading: bool) -> None:
        self._is_loading = loading
        state = tk.DISABLED if loading else tk.NORMAL
        self._send_btn.configure(state=state)

        if loading:
            self._write("⏳ Generando respuesta…\n", "loading")
            self._status_var.set("Esperando respuesta de Ollama…")
        else:
            self._status_var.set("↵ Enter para enviar  •  Shift+Enter nueva línea")

    def _remove_loading_indicator(self) -> None:
        """Elimina la línea del indicador de carga del chat."""
        self._chat_text.configure(state=tk.NORMAL)
        content = self._chat_text.get("1.0", tk.END)
        loading_text = "⏳ Generando respuesta…\n"
        idx = content.rfind(loading_text)
        if idx != -1:
            start = f"1.0 + {idx}c"
            end = f"1.0 + {idx + len(loading_text)}c"
            self._chat_text.delete(start, end)
        self._chat_text.configure(state=tk.DISABLED)

    def _clear_chat(self) -> None:
        self._chat_text.configure(state=tk.NORMAL)
        self._chat_text.delete("1.0", tk.END)
        self._chat_text.configure(state=tk.DISABLED)
