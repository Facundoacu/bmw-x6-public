from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import requests
from ..config import API_URL
import json
from ..contexto.schema import SCHEMA


schema_str = json.dumps(SCHEMA, indent=2, ensure_ascii=False) # Use indent for readability, ensure_ascii=False for proper char rendering
escaped_schema_str = schema_str.replace("{", "{{").replace("}", "}}")


DESCRIPCION_GENERAL = f""" 
     Esquema general:
     {escaped_schema_str}

    Consideraciones extras del esquema:
    Se Aprueba con 4 o mas.
    La historia academica, representa examenes de cursadas y examenes finales. si la historia academica tiene id_cursa, es de una cursada, si no de un examen final.
    Cuando se habla de año academico, hablamos de años del 1 al 5. Cada materia tiene en su estructura el anio academico en el que se dicta.
    Cuando se habla de recursar una materia, hay que buscar una historia academica con nota_cursada desaprobada para la materia.
"""

class DocumentacionInput(BaseModel):
    """
    Input para la herramienta de documentación.
    """
    param: str = Field(
        description="Parámetro opcional para compatibilidad.",
        default=""
    )

class DocumentacionTool(BaseTool):
    name: str = "Consultar Documentación API Guarani"
    description: str = (
        "Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani y/o informacion general."
        "y qué parámetros acepta cada uno. Esta herramienta devuelve la documentación técnica "
        "(OpenAPI/Swagger) en formato JSON, que describe todos los endpoints, métodos, parámetros "
        "y entidades disponibles en la API. Lee y analiza esta documentación antes de intentar "
        "hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los "
        "parámetros adecuados. No uses esta herramienta para responder preguntas generales o "
        "cuando ya conoces el endpoint y los parámetros necesarios."
    )
    args_schema: Type[BaseModel] = DocumentacionInput

    def _run(self, param: str = "", **kwargs) -> dict:
        print("[DEBUG] Llamando a la documentación Swagger de la API Guarani...", param)
        response = requests.get(f"{API_URL}/v3/api-docs")
        print(f"[DEBUG] Respuesta status: {response.status_code}")
        
        api_docs_json = response.json()
        
        return {
            "api_docs": api_docs_json,
            "schema_info": DESCRIPCION_GENERAL
        }

    async def _arun(self, param: str = "", **kwargs) -> dict:
        raise NotImplementedError(f"{self.name} asynchronous execution (_arun) not implemented.")
