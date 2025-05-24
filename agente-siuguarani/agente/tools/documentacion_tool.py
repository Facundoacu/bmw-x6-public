from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import requests
from ..config import API_URL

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
        "Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani "
        "y qué parámetros acepta cada uno. Esta herramienta devuelve la documentación técnica "
        "(OpenAPI/Swagger) en formato JSON, que describe todos los endpoints, métodos, parámetros "
        "y entidades disponibles en la API. Lee y analiza esta documentación antes de intentar "
        "hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los "
        "parámetros adecuados. No uses esta herramienta para responder preguntas generales o "
        "cuando ya conoces el endpoint y los parámetros necesarios."
    )
    args_schema: Type[BaseModel] = DocumentacionInput

    def _run(self, param: str = "", **kwargs) -> dict:
        print("[DEBUG] Llamando a la documentación Swagger de la API Guarani... ", param)
        response = requests.get(f"{API_URL}/v3/api-docs")
        print(f"[DEBUG] Respuesta status: {response.status_code}")
        return response.json()

    async def _arun(self, param: str = "", **kwargs) -> dict:
        raise NotImplementedError(f"{self.name} asynchronous execution (_arun) not implemented.")
