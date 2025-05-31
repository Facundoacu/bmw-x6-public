from fastapi import FastAPI
from pydantic import BaseModel
from langchain.memory import ConversationBufferMemory
from agente.agentes.agente_general import crear_agente_general
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE

app = FastAPI()

# Mapa para mantener la memoria por cada chat_id
chat_memories = {}
agente_general_por_chat = {}

# Variables de estado por chat_id
estado_por_chat = {}
consulta_refinada_por_chat = {}

# Modelo para los requests
class ChatRequest(BaseModel):
    chat_id: str
    mensaje: str

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    chat_id = request.chat_id
    mensaje_usuario = request.mensaje

    # Inicializar memoria si no existe para este chat_id
    if chat_id not in chat_memories:
        chat_memories[chat_id] = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        agente_general_por_chat[chat_id] = crear_agente_general(chat_memories[chat_id])
        estado_por_chat[chat_id] = "refinamiento"
        consulta_refinada_por_chat[chat_id] = None

    memory = chat_memories[chat_id]
    agente_general = agente_general_por_chat[chat_id]
    estado = estado_por_chat[chat_id]

    if estado == "refinamiento":
        agent_input_str = f"{AGENTE_GENERAL_SYSTEM_MESSAGE}\nUsuario: {mensaje_usuario}"
        respuesta_dict = agente_general.invoke({"input": agent_input_str})
        respuesta = respuesta_dict.get("output", "")

        if "<consulta-refinada>" in respuesta:
            try:
                refinada = respuesta.split("<consulta-refinada>:", 1)[1].strip()
                if refinada:
                    consulta_refinada_por_chat[chat_id] = refinada
                    return {
                        "respuesta": f"Confirmá si esta es tu consulta: '{refinada}'",
                        "requiere_confirmacion": True
                    }
                else:
                    return {
                        "respuesta": "La consulta refinada está vacía. ¿Podés intentar ser más específico?",
                        "requiere_confirmacion": False
                    }
            except IndexError:
                return {
                    "respuesta": "Hubo un error al procesar la consulta refinada.",
                    "requiere_confirmacion": False
                }

        return {
            "respuesta": respuesta,
            "requiere_confirmacion": False
        }

@app.post("/confirmacion")
def confirmacion_endpoint(request: ChatRequest):
    chat_id = request.chat_id
    mensaje_confirmacion = request.mensaje

    if chat_id not in chat_memories:
        return {"respuesta": "No hay una sesión activa para este chat_id. Iniciá con /chat."}

    memory = chat_memories[chat_id]
    agente_general = agente_general_por_chat[chat_id]
    consulta_refinada = consulta_refinada_por_chat.get(chat_id)

    if not consulta_refinada:
        return {"respuesta": "No hay una consulta refinada pendiente de confirmar."}

    prompt_confirmacion = (
        f"Instrucción Especial: El usuario ha respondido a una solicitud de confirmación sobre una consulta previamente refinada. "
        f"Tu tarea es interpretar su respuesta y determinar si es una aceptación para proceder o un rechazo/modificación.\n"
        f"Consulta Refinada Propuesta: '{consulta_refinada}'\n"
        f"Respuesta del Usuario a la Confirmación: '{mensaje_confirmacion}'\n"
        f"- Si la respuesta indica una aceptación clara (ej. 'sí', 'dale', 'procede'), responde con <confirmacion-positiva>.\n"
        f"- Si indica un rechazo o cambio, responde con <confirmacion-negativa> seguido de una breve explicación."
    )

    interpretacion = agente_general.invoke({"input": prompt_confirmacion}).get("output", "")
    
    if "<confirmacion-positiva>" in interpretacion:
        estado_por_chat[chat_id] = "procesamiento"
        agente_especializado = crear_agente_especializado()
        prompt_especialista = generar_prompt(consulta_refinada)

        respuesta_final_dict = agente_especializado.invoke({"input": prompt_especialista})
        respuesta_especializada = respuesta_final_dict.get("output", "No se pudo obtener respuesta.")

        # Resetear estado
        estado_por_chat[chat_id] = "refinamiento"
        consulta_refinada_por_chat[chat_id] = None

        return {"respuesta": respuesta_especializada}

    elif "<confirmacion-negativa>" in interpretacion:
        estado_por_chat[chat_id] = "refinamiento"
        consulta_refinada_por_chat[chat_id] = None
        return {
            "respuesta": f"No se confirmó la consulta. {interpretacion}",
            "requiere_confirmacion": False
        }

    return {
        "respuesta": "No entendí si querés proceder o no. Podés responder con 'sí' o explicar mejor.",
        "requiere_confirmacion": True
    }

# Para correr con uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("agente.main:app", host="127.0.0.1", port=8000, reload=True)