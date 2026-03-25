# 📊 Análisis de Rendimiento — Modelos LLM con Ollama

## 🧠 Modelos evaluados
- gemma2:2b (~2B parámetros)
- llama3.2:3b (~3B parámetros)
- llama3.1:8b (~8B parámetros)

---

## 📋 Tabla de tiempos y calidad

| MODELO | PARÁMETROS | PROMPT SIMPLE | PROMPT MEDIO | PROMPT COMPLEJO | CALIDAD (1-5) |
|--------|------------|---------------|---------------|------------------|---------------|
| gemma2:2b | ~2B | 12.08 seg | 11.34 seg | 51.92 seg | 3 |
| llama3.2:3b | ~3B | 11.55 seg | 17.50 seg | 12.72 seg | 2 |
| llama3.1:8b | ~8B | 33.48 seg | 34.27 seg | 117.08 seg | 4 |

> La calidad fue evaluada considerando precisión, coherencia y utilidad de la respuesta.

---

## 📈 Gráfica 1 — Tiempo vs Modelo

```python
import matplotlib.pyplot as plt
import numpy as np

modelos = ['gemma2:2b', 'llama3.2:3b', 'llama3.1:8b']

t_simple = [12.08, 11.55, 33.48]
t_medio = [11.34, 17.50, 34.27]
t_complejo = [51.92, 12.72, 117.08]

x = np.arange(len(modelos))
width = 0.25

fig, ax = plt.subplots()

ax.bar(x - width, t_simple, width, label='Prompt simple')
ax.bar(x, t_medio, width, label='Prompt medio')
ax.bar(x + width, t_complejo, width, label='Prompt complejo')

ax.set_xlabel('Modelo')
ax.set_ylabel('Tiempo (segundos)')
ax.set_title('Tiempo de respuesta vs Modelo')
ax.set_xticks(x)
ax.set_xticklabels(modelos)
ax.legend()

plt.tight_layout()
plt.savefig('grafica_tiempos.png')
plt.show()
```

---

## 📉 Gráfica 2 — Parámetros vs Tiempo promedio

```python
import matplotlib.pyplot as plt

parametros = [2, 3, 8]  # en billones

tiempo_promedio = [
    (12.08 + 11.34 + 51.92)/3,
    (11.55 + 17.50 + 12.72)/3,
    (33.48 + 34.27 + 117.08)/3
]

plt.scatter(parametros, tiempo_promedio)

plt.xlabel('Parámetros (Billones)')
plt.ylabel('Tiempo promedio (segundos)')
plt.title('Parámetros vs Tiempo de respuesta')

plt.tight_layout()
plt.savefig('grafica_dispersion.png')
plt.show()
```

---

## 🧠 Análisis comparativo

El modelo gemma2:2b mostró buen rendimiento en tareas simples y medias, pero falló en tareas complejas generando código incorrecto.

El modelo llama3.2:3b presentó comportamiento inconsistente, con errores conceptuales en tareas intermedias y rechazo en tareas complejas.

El modelo llama3.1:8b ofreció la mejor calidad general en respuestas, aunque con tiempos significativamente más altos y errores técnicos en la implementación de APIs.

---

## 🧠 Conclusiones

- Existe una relación directa entre el número de parámetros y el tiempo de respuesta.
- Los modelos más grandes son más precisos, pero más lentos.
- Los modelos pequeños son rápidos, pero menos confiables en tareas complejas.
- No existe un modelo perfecto: hay un equilibrio entre velocidad y calidad.

---

## 🧠 Reflexión

El uso de modelos locales como Ollama permite mayor privacidad, ya que los datos no salen del computador del usuario, a diferencia de los modelos en la nube.

Además, estos modelos pueden ser aplicados en entornos educativos, automatización local y asistencia sin conexión a internet.

## ⚠️ Limitaciones

- Los resultados pueden variar según el hardware
- Algunos modelos pueden fallar en prompts complejos
- El rendimiento depende de la RAM disponible

## 🚀 Trabajo futuro

- Integrar más modelos
- Mejorar la interfaz gráfica
- Optimizar tiempos de respuesta