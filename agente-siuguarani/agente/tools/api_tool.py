from langchain.tools import BaseTool
from typing import Type, Optional
from pydantic import BaseModel, Field, root_validator
import requests
from ..config import API_URL

class APIGuaraniInput(BaseModel):
    """
    Input para la herramienta de consulta a la API Guarani.
    """
    params: dict = Field(description="Diccionario con 'url' y opcionalmente 'query_params'. Ejemplo: {\"url\": \"/v1/estudiante/historia-academica\", \"query_params\": {'legajo': 12345}} IMPORTANTE tenes que usar comillas dobles para las llaves y valores.")

    @root_validator(pre=True)
    def validate_and_convert_params(cls, values):
        params = values.get("params")
        if isinstance(params, str):
            import json
            try:
                values["params"] = json.loads(params.replace("'", "\""))
            except json.JSONDecodeError as e:
                raise ValueError(f"El parámetro 'params' no es un diccionario válido: {e}")
        print(f"[DEBUG] Validando y convirtiendo params: {values}")
        return values

class APIGuaraniTool(BaseTool):
    name: str = "Llamado API Guarani"
    description: str = (
        "Usa esta herramienta SOLO cuando ya sepas exactamente qué endpoint de la API Guarani necesitas consultar y qué parámetros requiere, según la documentación. "
        "EVITA a toda costa consultar directamente grandes volumenes de datos que no podras procesar, como por ejemplo /estudiantes/historia-academica."
        "Debes enviar un diccionario con la clave 'params', que incluya 'url' (ruta del endpoint, por ejemplo: '/v1/estudiante/estudiantes') y opcionalmente 'query_params' (diccionario de parámetros de consulta). "
        "NO inventes endpoints ni parámetros: usa solo los que aparecen en la documentación obtenida previamente. "
        "Antes de usar esta herramienta, asegúrate de tener la aprobación del usuario sobre el endpoint y los parámetros a consultar. "
        "La respuesta será un JSON con los datos solicitados. Analiza estos datos usando tu capacidad de razonamiento: puedes agrupar, contar, filtrar y detectar patrones para responder a las necesidades del usuario."
    )
    args_schema: Type[BaseModel] = APIGuaraniInput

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

        url = params.get("url")
        query_params = params.get("query_params", {})
        url_completa = f"{API_URL}/{url.lstrip('/')}" if url else None
        if not url_completa:
            print("[DEBUG] Error: No se pudo construir la URL completa del endpoint.")
            return {"error": "No se pudo construir la URL completa del endpoint."}
        
        
        response = requests.get(url_completa, params=query_params or {})
        print(f"[DEBUG] Respuesta status: {response.status_code})")
        return response.json()

    async def _arun(self, params: dict, **kwargs) -> dict:
        raise NotImplementedError(f"{self.name} asynchronous execution (_arun) not implemented.")
