from fastapi import FastAPI
from pydantic import BaseModel
from langchain.memory import ConversationBufferMemory
from agente.agentes.agente_general import crear_agente_general
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from agente.agentes.agente_encuesta import crear_agente_encuestas
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE
from agente.agentes.Memoria.Mongo import (
    inicializar_sesion, guardar_estado, agregar_mensaje)

# Mapa para mantener la memoria por cada chat_id
agente_general_por_chat = {}

# Variables de estado por chat_id
estado_por_chat = {}
consulta_refinada_por_chat = {}

# Modelo para los requests
class ChatRequest(BaseModel):
    chat_id: str
    mensaje: str

def procesar_mensaje(chat_id: str, mensaje_usuario: str):
    if chat_id not in agente_general_por_chat:
        memoria, estado, consulta_refinada = inicializar_sesion(chat_id)
        agente_general_por_chat[chat_id] = crear_agente_general(memoria)
        estado_por_chat[chat_id] = estado
        consulta_refinada_por_chat[chat_id] = consulta_refinada

    agente_general = agente_general_por_chat[chat_id]
    estado = estado_por_chat[chat_id]

    agregar_mensaje(chat_id, "usuario", mensaje_usuario)

    if estado == "refinamiento":
        agent_input_str = f"{AGENTE_GENERAL_SYSTEM_MESSAGE}\nUsuario: {mensaje_usuario}"
        respuesta_dict = agente_general.invoke({"input": agent_input_str})
        respuesta = respuesta_dict.get("output", "")

        agregar_mensaje(chat_id, "agente", respuesta)

        if "<consulta-refinada>" in respuesta:
            try:
                refinada = respuesta.split("<consulta-refinada>:", 1)[1].strip()
                if refinada:
                    consulta_refinada_por_chat[chat_id] = refinada
                    guardar_estado(chat_id, "refinamiento", refinada)
                    return {
                        "respuesta": f"Confirmá si esta es tu consulta: '{refinada}'",
                        "requiere_confirmacion": True
                    }
                else:
                    return {"respuesta": "La consulta refinada está vacía.", "requiere_confirmacion": False}
            except IndexError:
                return {"respuesta": "Error al procesar la consulta refinada.", "requiere_confirmacion": False}

        guardar_estado(chat_id, "refinamiento")
        return {"respuesta": respuesta, "requiere_confirmacion": False}

def es_consulta_de_encuesta(consulta: str) -> bool:
    palabras_clave = ["encuesta", "opinión", "satisfacción", "formularios", "valoración"]
    return any(palabra in consulta.lower() for palabra in palabras_clave)

def procesar_confirmacion(chat_id: str, mensaje_confirmacion: str):
    if chat_id not in agente_general_por_chat:
        memoria, estado, consulta_refinada = inicializar_sesion(chat_id)
        agente_general_por_chat[chat_id] = crear_agente_general(memoria)
        estado_por_chat[chat_id] = estado
        consulta_refinada_por_chat[chat_id] = consulta_refinada

    agente_general = agente_general_por_chat[chat_id]
    consulta_refinada = consulta_refinada_por_chat.get(chat_id)

    if not consulta_refinada:
        return {"respuesta": "No hay una consulta refinada pendiente de confirmar."}

    agregar_mensaje(chat_id, "usuario", mensaje_confirmacion)

    prompt_confirmacion = (
        f"Instrucción Especial: El usuario ha respondido a una solicitud de confirmación sobre una consulta previamente refinada. "
        f"Tu tarea es interpretar su respuesta y determinar si es una aceptación para proceder o un rechazo/modificación.\n"
        f"Consulta Refinada Propuesta: '{consulta_refinada}'\n"
        f"Respuesta del Usuario a la Confirmación: '{mensaje_confirmacion}'\n"
        f"- Si la respuesta indica una aceptación clara (ej. 'sí', 'dale', 'procede'), responde con <confirmacion-positiva>.\n"
        f"- Si indica un rechazo o cambio, responde con <confirmacion-negativa> seguido de una breve explicación."
    )

    interpretacion = agente_general.invoke({"input": prompt_confirmacion}).get("output", "")
    agregar_mensaje(chat_id, "agente", interpretacion)

    if "<confirmacion-positiva>" in interpretacion:
        estado_por_chat[chat_id] = "procesamiento"
        guardar_estado(chat_id, "procesamiento", consulta_refinada)

    # Selección automática del agente
    if es_consulta_de_encuesta(consulta_refinada):
        agente_especializado = crear_agente_encuestas()
    else:
        agente_especializado = crear_agente_especializado

    prompt_especialista = generar_prompt(consulta_refinada)
    respuesta_final_dict = agente_especializado.invoke({"input": prompt_especialista})
    respuesta_especializada = respuesta_final_dict.get("output", "No se pudo obtener respuesta.")

    agregar_mensaje(chat_id, "agente", respuesta_especializada)

    # Repregunta para continuar
    prompt_repregunta = f"""La respuesta del Agente fue: {respuesta_especializada} ... [instrucciones de seguimiento]"""
    repregunta = agente_general.invoke({"input": prompt_repregunta}).get("output", "")
    agregar_mensaje(chat_id, "agente", repregunta)

    estado_por_chat[chat_id] = "refinamiento"
    consulta_refinada_por_chat[chat_id] = None
    guardar_estado(chat_id, "refinamiento", None)

    return {"respuesta": respuesta_especializada}

