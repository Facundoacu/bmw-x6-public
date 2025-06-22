from langchain.tools import BaseTool
from typing import Type, Optional
from pydantic import BaseModel, Field, root_validator
import requests
from ..env import API_URL
from agente.agentes.Memoria.Mongo import agregar_log_chat
from ..routers.incidencia_router import Grafico, Log, agregar_grafico_a_incidencia, agregar_log_a_incidencia


class APIGuaraniTool(BaseTool):
    name: str = "Llamado API Guarani"
    description: str = (
        "Usa esta herramienta SOLO cuando ya sepas exactamente qué endpoint de la API Guarani necesitas consultar y qué parámetros requiere, según la documentación. "
        "EVITA a toda costa consultar directamente grandes volumenes de datos que no podras procesar, como por ejemplo /estudiantes/historia-academica."
        "Debes enviar un diccionario con la clave 'params', que incluya 'url' (ruta del endpoint, por ejemplo: '/v1/estudiante/estudiantes') y opcionalmente 'query_params' (diccionario de parámetros de consulta). "
        "NO inventes endpoints ni parámetros: usa solo los que aparecen en la documentación obtenida previamente. "
        "Antes de usar esta herramienta, asegúrate de tener la aprobación del usuario sobre el endpoint y los parámetros a consultar. "
        "La respuesta será un JSON con los datos solicitados. Analiza estos datos usando tu capacidad de razonamiento: puedes agrupar, contar, filtrar y detectar patrones para responder a las necesidades del usuario."
        "Para saber que profesores dictan una materia, podes usar el endpoint de profesor/profesores, que te da cada profesor con sus materias que dicta"
        " la respuesta no tiene la clave 'data'  corregir el código para manejar la estructura de la respuesta correctamente. siempre que se consulte un endpoint, la respuesta es un json, y no tiene la clave 'data'. "
        "Accede directamente a la lista de cuando se llame al hisoria-academica sin asumir que está dentro de una clave 'data'."
    )
 
    def _run(self, params: dict, **kwargs) -> dict:
        print(f"[DEBUG] Llamando a la API Guarani... params={params}")
        # Verificar si params es una cadena y convertirla a diccionario
        
        
        if isinstance(params, str):
            import json
            try:
                params = json.loads(params.replace("'", "\""))
                params = params.get("params", {})
            except json.JSONDecodeError as e:
                print(f"[DEBUG] Error al parsear params: {e}")
                return {"error": "El parámetro 'params' no es un diccionario válido."}
        #chat_id = params.get("chat_id")
        url = params.get("url")
        query_params = params.get("query_params", {})
        url_completa = f"{API_URL}/{url.lstrip('/')}" if url else None
        #if chat_id and url:
        #    agregar_log_por_chat_id(chat_id, f"Inicio consulta a API Guaraní con endpoint: {url}")
        if url_completa and "estudiante/historia-academica" in url_completa:
            print("[DEBUG] Error: No se debe consultar el endpoint historia-academica directamente.")
            return {
                "error": "No se debe consultar el endpoint historia-academica directamente. "
                "Este endpoint devuelve muchos datos, solo podes consutlarlo con la herramienta de python para"
                "procesar los datos por codigo."
            }


        if not url_completa:
            print("[DEBUG] Error: No se pudo construir la URL completa del endpoint.")
            return {"error": "No se pudo construir la URL completa del endpoint."}
        
        
        response = requests.get(url_completa, params=query_params or {})
        #if chat_id:
        #   agregar_log_chat(chat_id, f"Consulta a {url} finalizada con status {response.status_code}")
        #    agregar_log_por_chat_id(chat_id, f"Respuesta recibida desde API Guaraní con status: {response.status_code}")
        print(f"[DEBUG] Respuesta status: {response.status_code})")
        print("[DEBUG] JSON recibido:", response.json())  # <-- Esto
        return response.json()

    async def _arun(self, params: dict, **kwargs) -> dict:
        raise NotImplementedError(f"{self.name} asynchronous execution (_arun) not implemented.")