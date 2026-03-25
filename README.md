# 🤖 Chat Local con LLM — Ollama + Python + Tkinter

> Aplicación de escritorio para interactuar con modelos de lenguaje ejecutados **localmente** mediante Ollama. Sin conexión a la nube. Sin filtros externos. Tus datos permanecen en tu equipo.

---

## 📌 Descripción

Este proyecto implementa una interfaz gráfica en Python (Tkinter) que permite conversar con modelos LLM open-source a través de la API local de Ollama. El usuario puede seleccionar el modelo, enviar mensajes, visualizar el historial de conversación y medir el tiempo de respuesta en tiempo real.

---

## ⚙️ Requisitos del sistema

| Componente | Requisito mínimo |
|---|---|
| Sistema operativo | Windows, Linux o macOS |
| RAM para gemma2:2b | 4 GB |
| RAM para llama3.2:3b | 6 GB |
| RAM para llama3.1:8b | 8 GB |
| Python | 3.10 o superior |
| Ollama | Instalado y ejecutándose |

---

## 📥 Prerrequisitos

### 1. Instalar Ollama

Descarga el instalador desde: [https://ollama.com/download](https://ollama.com/download)

Verifica la instalación:

```bash
ollama --version
```

### 2. Descargar los modelos

```bash
ollama pull gemma2:2b
ollama pull llama3.2:3b
ollama pull llama3.1:8b
```

---

## 🛠️ Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/mi-chat-llm.git
cd mi-chat-llm

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux / macOS

# 4. Instalar dependencias
pip install -r requirements.txt
```

---

## ▶️ Uso

```bash
python main.py
```

### Funciones disponibles

- 💬 Enviar mensajes al modelo seleccionado
- 🔄 Cambiar de modelo en tiempo real (2B, 3B, 8B)
- 📜 Ver historial completo de conversación
- ⏱️ Medir tiempo de respuesta por mensaje
- 🗑️ Limpiar el chat con un clic

---

## 🧠 Modelos disponibles

| Modelo | Parámetros | Características |
|---|---|---|
| `gemma2:2b` | ~2B | Rápido, respuestas básicas |
| `llama3.2:3b` | ~3B | Balance entre velocidad y calidad |
| `llama3.1:8b` | ~8B | Alta calidad, más lento |

---

## 📊 Análisis de rendimiento

Se evaluaron los tres modelos con prompts de complejidad creciente (simple, medio, complejo), midiendo el tiempo de respuesta y la calidad de cada respuesta en una escala de 1 a 5.

| Modelo | Prompt simple | Prompt medio | Prompt complejo | Calidad (1–5) |
|---|---|---|---|---|
| gemma2:2b | 12.08 s | 11.34 s | 51.92 s | 3 |
| llama3.2:3b | 11.55 s | 17.50 s | 12.72 s | 2 |
| llama3.1:8b | 33.48 s | 34.27 s | 117.08 s | 4 |

Consulta el análisis completo en: [`ANALISIS.md`](./ANALISIS.md)

---

## 🔐 Privacidad

Al utilizar modelos locales con Ollama, **ningún dato abandona el equipo del usuario**. A diferencia de soluciones basadas en la nube (OpenAI, Gemini, Claude API), este enfoque garantiza:

- Privacidad total de las conversaciones
- Funcionamiento sin conexión a internet
- Sin costos por tokens ni suscripciones

---

## 🧩 Estructura del proyecto

```
mi-chat-llm/
├── main.py               # Punto de entrada de la aplicación
├── requirements.txt      # Dependencias Python
├── ANALISIS.md           # Análisis de rendimiento de los modelos
├── grafica_tiempos.png   # Gráfica de tiempos por tipo de prompt
├── grafica_dispersion.png # Gráfica parámetros vs tiempo promedio
└── README.md
```

---

## 📌 Conclusiones

- Existe una relación directa entre el número de parámetros y el tiempo de respuesta.
- Los modelos más grandes ofrecen mayor calidad, pero son significativamente más lentos.
- Los modelos pequeños son rápidos, pero menos confiables en tareas complejas.
- No existe un modelo perfecto: la elección depende del equilibrio entre velocidad y precisión requerido.

---

## 👤 Autor

**Miguel Castro**
SENA — Regional Tolima
Curso: *Aplicación de Apps de Inteligencia Artificial* (2026)

---

## 🚀 Nota final

Este proyecto demuestra la implementación práctica de modelos de Deep Learning en entornos locales, integrando interfaz gráfica, consumo de API REST y análisis comparativo de rendimiento. Sirve como punto de partida para explorar el uso de LLMs open-source en aplicaciones educativas, automatización y asistencia sin conexión a internet.
