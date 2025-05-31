# agente/main_fastapi.py

from fastapi import FastAPI
from pydantic import BaseModel

from agente.agentes.agente_general import crear_agente_general
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE
from langchain.memory import ConversationBufferMemory

# Inicializar FastAPI
app = FastAPI()

# Memorias por chat_id
chat_memorias = {}
agente_general_por_chat = {}
estado_por_chat = {}
consulta_refinada_por_chat = {}

# Modelo de entrada
class ChatRequest(BaseModel):
    chat_id: str
    mensaje: str

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    chat_id = request.chat_id
    mensaje_usuario = request.mensaje

    # Inicializar memoria si no existe
    if chat_id not in chat_memorias:
        chat_memorias[chat_id] = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        agente_general_por_chat[chat_id] = crear_agente_general(chat_memorias[chat_id])
        estado_por_chat[chat_id] = "inicio"
        consulta_refinada_por_chat[chat_id] = ""

    agente = agente_general_por_chat[chat_id]
    respuesta = agente.run(mensaje_usuario)

    return {"respuesta": respuesta}