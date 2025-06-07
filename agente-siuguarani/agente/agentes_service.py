from fastapi import FastAPI
from pydantic import BaseModel
from langchain.memory import ConversationBufferMemory
from agente.agentes.agente_general import crear_agente_general
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from agente.agentes.agente_metricas import crear_agente_bienvenida_metricas, generar_prompt_bienvenida
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE

import re

# Mapa para mantener la memoria por cada chat_id
agente_general_por_chat = {}

# Variables de estado por chat_id
estado_por_chat = {}
consulta_refinada_por_chat = {}

# Modelo para los requests
class ChatRequest(BaseModel):
    chat_id: str
    mensaje: str


def procesar_mensaje(chat_id:str, mensaje_usuario:str):

    # Inicializar memoria si no existe para este chat_id
    if chat_id not in agente_general_por_chat:
        memoria = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        agente_general_por_chat[chat_id] = crear_agente_general(memoria)
        estado_por_chat[chat_id] = "refinamiento"
        consulta_refinada_por_chat[chat_id] = None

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

def procesar_confirmacion(chat_id:str, mensaje_confirmacion:str):

    if chat_id not in agente_general_por_chat:
        return {"respuesta": "No hay una sesión activa para este chat_id. Iniciá con /chat."}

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

        prompt_agente_general = ("""
             "La respuesta del Agente fue:" {respuesta_especializada}                      
             Preguntale que le parecen los resultados obtenidos, si está satisfecho con la respuesta o si necesita más información. 
             Si está satisfecho, finaliza la conversación. Si necesita más información, vuelve a iniciar el proceso de refinamiento considerando toda la informacion.
             Es FUNDAMENTAL que entiendas que, el flujo a partir de ahora se reinicia. con lo cual tenes que volver a encontrar la consulta refinada, retornar el tag <consulta-refinada>, etc.
             Si el Usuario te pide nuevos datos, o nuevos analisis en funcion de los resultados obtenidos, es importante que la consulta refinada que generes tenga la informacion que conoces.
             Por ejemplo, si el resultado fueron materias, y el usuario te pide que le digas que profesores dictan esas materias, tenes que generar una consulta refinada que pida los profesores de esas materias.       
             
                                                              """)
        # Esto hace que el agente general vuelva a iniciar el proceso de refinamiento, pero con la información de los resultados.
        # repregunta_agente_general generalmente ser algo como "Te interesaron los resultados, ¿te gustaría que te ayude con algo más?"
        # Podemos enviarsela al front para que ademas de los resultados muestre este siguiente mensaje
        
        repregunta_agente_general = agente_general.invoke({"input": prompt_agente_general})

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

def generar_recomendacion(chat_id: str):
    agente_bienvenida = crear_agente_bienvenida_metricas()
    prompt = generar_prompt_bienvenida()

    respuesta_inicial = agente_bienvenida.run(prompt)

    recomendaciones = extraer_metricas_de_texto(respuesta_inicial)

    return {
        "respuesta": recomendaciones,
    }

def extraer_metricas_de_texto(texto: str):
    """
    Extrae las métricas desde un texto con formato numerado como:
    1. Nombre: Descripción.
    2. ...
    Devuelve una lista de diccionarios con 'titulo' y 'descripcion'
    """
    patron = r"\d+\.\s*(.*?):\s*(.*?)(?=\n\d+\.|\Z)"
    coincidencias = re.findall(patron, texto, re.DOTALL)

    return [
        {"titulo": titulo.strip(), "descripcion": descripcion.strip()}
        for titulo, descripcion in coincidencias
    ]