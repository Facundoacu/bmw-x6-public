from fastapi import FastAPI
from pydantic import BaseModel
from langchain.memory import ConversationBufferMemory
from agente.agentes.agente_general import crear_agente_general
from agente.agentes.agente_incidencia import crear_agente_incidencia, generar_prompt_incidencia
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from agente.agentes.agente_traductor import crear_agente_traductor, crear_prompt_traductor
from agente.agentes.agente_encuesta import crear_agente_encuestas
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE
from agente.agentes.Memoria.Mongo import (inicializar_sesion, guardar_estado, agregar_mensaje)
from agente.agentes.agente_metricas import crear_agente_bienvenida_metricas, generar_prompt_bienvenida
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE
import re
from langchain.schema import OutputParserException


# Mapa para mantener la memoria por cada chat_id
agente_general_por_chat = {}

# Variables de estado por chat_id
estado_por_chat = {}
consulta_refinada_por_chat = {}
agente_especializado_por_chat = {}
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

                    #  Acá clasificás la consulta refinada
                    prompt_deteccion = f"""
                    Dado el siguiente texto, indicá a qué dominio pertenece. 
                    Texto: '{refinada}'
                    Respuestas posibles: <dominio:encuesta>, <dominio:historia-academica>, <dominio:otro>.
                    Solo respondé con una de esas etiquetas, sin explicaciones.
                    """
                    clasificacion = agente_general.invoke({"input": prompt_deteccion}).get("output", "")
                    if "<dominio:encuesta>" in clasificacion:
                        agente_especializado_por_chat[chat_id] = "encuesta"
                        print(f"Agente especializado para {chat_id} es encuesta.")
                    else:
                        agente_especializado_por_chat[chat_id] = "default"

                    return {
                        "respuesta": f"Confirmá si esta es tu consulta: '{refinada}'",
                        "requiere_confirmacion": True
                        }
            except Exception as e:
                # Manejo simple del error, podrías personalizar el mensaje si lo deseas
                return {"respuesta": "Ocurrió un error al procesar la consulta refinada.", "requiere_confirmacion": False}
        guardar_estado(chat_id, "refinamiento")
        return {"respuesta": respuesta, "requiere_confirmacion": False}
    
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
        f"- Si detectas una expresión positiva (sin ser estrictos), responde con <confirmacion-positiva>.\n"
        f"- Si indica un rechazo o cambio, responde con <confirmacion-negativa> seguido de una breve explicación."
    )

    interpretacion = agente_general.invoke({"input": prompt_confirmacion}).get("output", "")
    agregar_mensaje(chat_id, "agente", interpretacion)

    if "<confirmacion-positiva>" in interpretacion:
        estado_por_chat[chat_id] = "procesamiento"
        guardar_estado(chat_id, "procesamiento", consulta_refinada)

        # agente guardado 
        tipo_agente = agente_especializado_por_chat.get(chat_id, "encuesta")
        if tipo_agente == "encuesta":
            agente_especializado = crear_agente_encuestas()
        else:
            agente_especializado = crear_agente_especializado()

        prompt_especialista = generar_prompt(consulta_refinada)
        respuesta_final_dict = agente_especializado.invoke({"input": prompt_especialista})
        respuesta_especializada = respuesta_final_dict.get("output", "No se pudo obtener respuesta.")

        agregar_mensaje(chat_id, "agente", respuesta_especializada)

        # Repregunta
        prompt_repregunta = f"""Resultados: {respuesta_especializada} ... 
            Encargate de formular una repregunta al usuario para que pueda aclarar o refinar aún más la consulta.
            Si el usuario te habla de los resultados, tenes que ser capaz de interpretarlos para responderle
            Ademas, el usuario puede querer refinar los resultados
        """
        repregunta = agente_general.invoke({"input": prompt_repregunta}).get("output", "")
        agregar_mensaje(chat_id, "agente", repregunta)

        estado_por_chat[chat_id] = "refinamiento"
        consulta_refinada_por_chat[chat_id] = None
        guardar_estado(chat_id, "refinamiento", None)

        return {"respuesta": respuesta_especializada}

    elif "<confirmacion-negativa>" in interpretacion:
        estado_por_chat[chat_id] = "refinamiento"
        consulta_refinada_por_chat[chat_id] = None
        guardar_estado(chat_id, "refinamiento", None)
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

def chat_preguntas_alumnos(chat_id: str, mensaje_usuario: str):
    if chat_id not in agente_especializado_por_chat:
        agente_especializado_por_chat[chat_id] = crear_agente_especializado()
    
    agente_especializado = agente_especializado_por_chat[chat_id]
    consulta_refinada = consulta_refinada_por_chat.get(chat_id)
    if not consulta_refinada:
        return {"respuesta": "No hay una consulta refinada pendiente de procesar."}
    try:
        respuesta_dict = agente_especializado.invoke(
            {"input": generar_prompt(consulta_refinada)},
            config={"handle_parsing_errors": True}  # Esto permite reintentar si falla el parser
        )
        respuesta = respuesta_dict.get("output", "Hubo un problema al obtener una respuesta.")
    
    except OutputParserException as e:
        respuesta = f"Lo siento, no se pudo interpretar correctamente la respuesta del modelo: {str(e)}"
    
    except Exception as e:
        respuesta = f"Ocurrió un error inesperado: {str(e)}"

    return {"respuesta": respuesta}

def procesar_pregunta_directa(mensaje_usuario: str):
    agente_traductor = crear_agente_traductor()

    respuesta_traducida = agente_traductor.invoke({"input": crear_prompt_traductor(mensaje_usuario)}).get("output", "<error>:No se pudo traducir la consulta.")
    

    if "<error>:" in respuesta_traducida:
        return {"respuesta": respuesta_traducida.split("<error>:", 1)[1].strip(), "error":True}
    
    elif "<traduccion>:" in respuesta_traducida:
        traduccion = respuesta_traducida.split("<traduccion>:", 1)[1].strip()
        if not traduccion:
            return {"respuesta": "No se pudo traducir la consulta.", "error":True}
        
        # Aquí podrías llamar al agente especializado con la traducción
        agente_especializado = crear_agente_especializado()
        respuesta = agente_especializado.invoke({"input": traduccion}).get("output")

        if not respuesta:
            return {"respuesta": "No se obtuvo respuesta del agente especializado.","error":True}  

        return {"respuesta": respuesta, "error":False}          
    
def procesar_creacion_incidencia(chat_id: str, mensaje_usuario: str):
    #consulta_refinada = consulta_refinada_por_chat.get(chat_id)
    consulta_refinada = 'Tasa de recursada por materia'
    agente_incidencia = crear_agente_incidencia()

    if consulta_refinada:
        prompt_confirmacion = (
            f"Instrucción Especial: El usuario ha respondido afirmativamente o negativamente para crear una incidencia. "
            f"Tu tarea es interpretar su respuesta y determinar si es una aceptación para proceder a crear la incidencia o un rechazo.\n"
            f"Chat Id: '{chat_id}'\n"
            f"Consulta Refinada: '{consulta_refinada}'\n"
            f"Respuesta del Usuario a la Confirmación: '{mensaje_usuario}'\n"
            f"- Si detectas una expresión positiva (sin ser estrictos), procede a crear la incidencia a partir de la consulta refinada usando la herramienta 'crear_incidencia'.\n"
            f"- Si indica un rechazo, responde preguntando como podes ayudarlo a encontrar una incidencia y no uses la herramienta 'crear_incidencia'."
            f"Si se crea o no la incidencia responde con un String (Sin formato JSON) con las claves 'respuesta'(String) y 'creoIncidencia' (boolean)"
            f"Por ejemplo: respuesta: Incidencia creada correctamente, creoIncidencia: true"
            f"Ejemplo de incidencia que no se pudo crear: respuesta: No se pudo crear la incidencia, creoIncidencia: false"
        )
        
        respuesta_agente = agente_incidencia.invoke(generar_prompt_incidencia(mensaje_usuario))
        texto_respuesta = respuesta_agente['output']
        match = re.search(r"respuesta:\s*(.*?),\s*creoIncidencia:\s*(true|false)", texto_respuesta, re.IGNORECASE)
        if match:
            respuesta = match.group(1).strip()
            creo = match.group(2).lower() == 'true'
            return {
                "respuesta": respuesta,
                "creoIncidencia": creo
            }
        else:
            return {
                "respuesta": "No se pudo interpretar la respuesta del agente.",
                "creoIncidencia": False
            }
    else:
        return {
            "respuesta": "No se encontró una consulta previa para este chat."
        }