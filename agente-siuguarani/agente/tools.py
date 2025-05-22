# Aquí se definirán las herramientas personalizadas para interactuar con la API

import requests
from .config import API_URL
from langchain.tools import Tool

def consultar_documentacion_api(param):
    
    print("[DEBUG] Llamando a la documentación Swagger de la API Guarani... ", param)
    response = requests.get(f"{API_URL}/v3/api-docs")  # O la ruta real de tu doc
    print(f"[DEBUG] Respuesta status: {response.status_code}")
    print(response.text)
    return response.text

consultar_documentacion_tool = Tool(
    name="Consultar Documentación API Guarani",
    func=consultar_documentacion_api,
    description="Obtiene la documentación Swagger de la API Guarani. SOLO hacelo cuando necesites acceder a datos del guarani. esto te dira cuales podes acceder y de que forma."
)


def llamado_api_guarani(params):
    print("[DEBUG] Llamando a la API Guarani...", params)
    # Si params es un string, intenta convertirlo a dict
    if isinstance(params, str):
        import json
        try:
            params = json.loads(params)
        except Exception as e:
            print("[DEBUG] Error al parsear params a dict:", e)
            return {"error": "No se pudo interpretar los parámetros enviados a la API."}
    url = params.get("url")
    query_params = params.get("query_params", {})
    url_completa = f"{API_URL}/{url.lstrip('/')}" if url else None
    if not url:
        print("[DEBUG] Error: No se proporcionó la URL del endpoint.")
        return {"error": "Falta el parámetro 'url' para llamar a la API."}
    if not url_completa:
        print("[DEBUG] Error: No se pudo construir la URL completa del endpoint.")
        return {"error": "No se pudo construir la URL completa del endpoint."}
    print(f"[DEBUG] Llamando a endpoint: {url_completa} con params: {query_params}")
    response = requests.get(url_completa, params=query_params)
    print(f"[DEBUG] Respuesta status: {response.status_code}")
    return response.text

llamado_api_guarani_tool = Tool(
    name="Llamado API Guarani",
    func=llamado_api_guarani,
    description=(
        "Llama a cualquier endpoint de la API Guarani. CUANDO NECESITES ACCEDER A DATOS. "
        "Debes indicar la URL completa del endpoint y los parámetros de consulta en un diccionario. "
        "SOLO datos obtenidos previamente de la documentacion de api. "
        "por parametro se debe enviar un diccionario con la url y query_params. Es importantisimo que el parametro siga estandard json de nombres entre doble comillas"
    )
)

# Tool de fallback para saludos y mensajes generales

def fallback_tool_func(params):
    print("[DEBUG] Llamando a la herramienta de fallback...", params)
   
    return "¡Hola! Soy el asistente de secretaría académica. ¿En qué puedo ayudarte? Si tienes una consulta específica sobre alumnos, materias, profesores o exámenes, por favor indícalo."

fallback_tool = Tool(
    name="Conversación General",
    func=fallback_tool_func,
    description="Responde saludos y mensajes generales cuando el usuario no solicita información específica de la API."
)

# Instrucciones para el agente:
# 1. Si no sabes qué endpoint usar, primero utiliza la tool 'Consultar Documentación API Guarani' para obtener la lista de endpoints y sus parámetros.
# 2. Luego, utiliza la tool 'Llamado API Guarani' pasando la URL del endpoint y los parámetros necesarios.
# 3. Siempre responde de manera clara y profesional.

# Exporta las tools para usarlas en main.py
TOOLS = [ fallback_tool, consultar_documentacion_tool, llamado_api_guarani_tool]