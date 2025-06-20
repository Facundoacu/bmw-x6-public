# agente/main_fastapi.py

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from agente.agentes.agente_general import crear_agente_general
from agente.agentes.agente_incidencia import crear_agente_incidencia
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE
from langchain.memory import ConversationBufferMemory
from agente.db.db_incidencia import get_db
from agente.agentes_service import procesar_mensaje, procesar_confirmacion, generar_recomendacion, procesar_pregunta_directa, procesar_creacion_incidencia
from agente.routers.incidencia_router import incidencia_router

# Inicializar FastAPI
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permití todos los orígenes o poné "http://localhost:3000" si querés limitar
    allow_credentials=True,
    allow_methods=["*"],  # Permití todos los métodos (POST, GET, etc.)
    allow_headers=["*"],  # Permití todos los headers
)

# Memorias por chat_id
chat_memorias = {}
agente_general_por_chat = {}
estado_por_chat = {}
consulta_refinada_por_chat = {}

app.include_router(incidencia_router)

# Modelo de entrada
class ChatRequest(BaseModel):
    chat_id: str
    mensaje: str

class ConsultaDirectaRequest(BaseModel):
    mensaje: str

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    chat_id = request.chat_id
    mensaje_usuario = request.mensaje
    respuesta = procesar_mensaje(chat_id, mensaje_usuario)

    return {"respuesta": respuesta}


@app.post("/confirmacion")
async def procesar_endpoint(request: ChatRequest):
    chat_id = request.chat_id
    mensaje_usuario = request.mensaje
    respuesta = procesar_confirmacion(chat_id, mensaje_usuario)

    return {"respuesta": respuesta}

@app.post("/recomendar")
async def chat_recomendacion(request: ChatRequest):
    chat_id = request.chat_id
    respuesta = generar_recomendacion(chat_id)
    
    return {"respuesta": respuesta["respuesta"]}

@app.post("/pregunta_directa")
async def chat_preguntas_alumnos(request: ConsultaDirectaRequest):
    mensaje_usuario = request.mensaje
    respuesta = procesar_pregunta_directa(mensaje_usuario)
    return {"respuesta": respuesta}

@app.post("/crear_incidencia")
async def crear_incidencia(request: ChatRequest):
    chat_id = request.chat_id
    mensaje_usuario = request.mensaje

    respuesta = procesar_creacion_incidencia(chat_id, mensaje_usuario)
    return {"respuesta": mensaje_usuario}