# 🤖 API de Agentes Inteligentes con FastAPI y LangChain

Este proyecto implementa una API REST para gestionar interacciones conversacionales usando **LangChain**. El sistema se compone de un agente general que refina las consultas del usuario y un agente especializado que responde consultas confirmadas.

## 📂 Componentes principales

### 1. `main_fastapi.py`

Este archivo define la **API REST** utilizando `FastAPI`. Contiene dos endpoints principales:

#### 🔹 `POST /chat`

- Recibe un mensaje del usuario (`chat_id` + `mensaje`).
- Llama a la función `procesar_mensaje` para que el **agente general** procese el mensaje.
- Devuelve una respuesta inmediata o una consulta refinada a confirmar.

#### 🔹 `POST /confirmacion`

- Recibe una respuesta del usuario respecto a una consulta refinada anterior.
- Llama a `procesar_confirmacion`, que analiza la intención del usuario (confirmación o rechazo).
- Si se confirma, se invoca el **agente especializado**.

```python
@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    # Maneja el mensaje inicial del usuario
    respuesta = procesar_mensaje(request.chat_id, request.mensaje)
    return {"respuesta": respuesta}

@app.post("/confirmacion")
async def procesar_endpoint(request: ChatRequest):
    # Procesa la confirmación del usuario
    respuesta = procesar_confirmacion(request.chat_id, request.mensaje)
    return {"respuesta": respuesta}

```
agentes_service.py
Este módulo contiene la lógica de interacción entre los agentes y el manejo del estado de la conversación.

Variables globales:
agente_general_por_chat: Mapa de chat_id a instancias del agente general.

estado_por_chat: Guarda el estado actual de cada chat (refinamiento o procesamiento).

consulta_refinada_por_chat: Guarda la consulta refinada pendiente de confirmación por cada chat.

🔹 procesar_mensaje(chat_id, mensaje_usuario)
Crea una nueva instancia del agente general si el chat_id es nuevo.

Usa un system_message para guiar al agente a refinar la consulta del usuario.

Si detecta una marca <consulta-refinada>:, pide confirmación.

Si no, simplemente devuelve la respuesta del agente general.

🔹 procesar_confirmacion(chat_id, mensaje_confirmacion)
Interpreta si el usuario confirma o rechaza la consulta refinada.

Usa el agente general para clasificar la respuesta del usuario:

Si responde con <confirmacion-positiva>, se crea un agente especializado, se genera el prompt y se invoca para obtener la respuesta final.

Si responde con <confirmacion-negativa>, se reinicia el ciclo de refinamiento.

Si no se entiende la respuesta, se pide mayor claridad.
