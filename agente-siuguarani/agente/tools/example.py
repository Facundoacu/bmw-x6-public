import httpx # Or 'requests' for synchronous only
from langchain.tools import BaseTool
from typing import Type, Optional
from pydantic import BaseModel, Field
import os

# (Optional) Configuration for external APIs, if your tool needs them
# opcionalmente aca configurar por otras apis, o lo que requiera usar las tools
# EXAMPLE_API_TOKEN = os.getenv("EXAMPLE_API_TOKEN", "your_default_token")
# EXAMPLE_BASE_API_URL = "https://api.example.com/v1"

class YourToolInput(BaseModel):
    """
    Define el input esperado para tu herramienta.
    Usa Pydantic Fields para descripciones y validación.
    """
    param1: str = Field(description="Description of the first parameter.")
    param2: Optional[int] = Field(None, description="Description of an optional second parameter.")
    # Add more parameters as needed for your tool

class YourCustomTool(BaseTool):
    """
    Un template para crear una herramienta personalizada de LangChain.
    Esta estructura de herramienta es útil para herramientas más complejas, especialmente aquellas que interactúan con APIs
    o que requieren esquemas de entrada específicos.
    """
    name: str = "YourCustomToolName" #Elegir un nombre descriptivo para el agente
    description: str = (

        "Describe el propósito de la herramienta y cuándo debería ser utilizada"
        "ejemplo: 'Útil para obtener X cuando necesitas Y basado en Z input.'"
    )
    args_schema: Type[BaseModel] = YourToolInput 

    def _run(self, param1: str, param2: Optional[int] = None, **kwargs) -> str:
        """

        Ejecucion sincrona de la herramienta.
        Este metodo es llamado cuando el agente usa la herramienta en un flujo sincrono.
        Los parametros deben coincidir con los campos en YourToolInput.
        """
        # Implement your tool's logic here.
        # Example:
        # result = f"Tool received: param1={param1}"
        # if param2 is not None:
        #     result += f", param2={param2}"
        #
        # # If interacting with an external API (synchronous example using 'requests'):
        # # try:
        # #     headers = {"Authorization": f"Bearer {EXAMPLE_API_TOKEN}"}
        # #     api_params = {"query_param": param1}
        # #     if param2 is not None:
        # #         api_params["optional_param"] = param2
        # #     response = requests.get(f"{EXAMPLE_BASE_API_URL}/your_endpoint", params=api_params, headers=headers)
        # #     response.raise_for_status() # Raises an exception for HTTP errors
        # #     data = response.json()
        # #     return f"Successfully fetched data: {data}"
        # # except requests.HTTPError as e:
        # #     return f"API Error: {e.response.status_code} - {e.response.text}"
        # # except Exception as e:
        # #     return f"An unexpected error occurred in the tool: {str(e)}"

        # return result
        raise NotImplementedError(f"{self.name} synchronous execution (_run) not implemented.")

    async def _arun(self, param1: str, param2: Optional[int] = None, **kwargs) -> str:
        """
        Asynchronous execution logic for the tool.
        Implement this if your agent or environment supports/requires async operations.
        The parameters should match the fields in YourToolInput.
        """
        # Implement your tool's asynchronous logic here.
        # Example:
        # result = f"Tool (async) received: param1={param1}"
        # if param2 is not None:
        #     result += f", param2={param2}"
        #
        # # If interacting with an external API (asynchronous example using 'httpx'):
        # # async with httpx.AsyncClient(timeout=10.0) as client:
        # #     try:
        # #         headers = {"Authorization": f"Bearer {EXAMPLE_API_TOKEN}"}
        # #         api_params = {"query_param": param1}
        # #         if param2 is not None:
        # #             api_params["optional_param"] = param2
        # #         response = await client.get(f"{EXAMPLE_BASE_API_URL}/your_endpoint", params=api_params, headers=headers)
        # #         response.raise_for_status() # Raises an exception for HTTP errors
        # #         data = response.json()
        # #         return f"Successfully fetched data (async): {data}"
        # #     except httpx.HTTPStatusError as e:
        # #         return f"API Error (async): {e.response.status_code} - {e.response.text}"
        # #     except Exception as e:
        # #         return f"An unexpected error occurred in the tool (async): {str(e)}"
        #
        # return result
        raise NotImplementedError(f"{self.name} asynchronous execution (_arun) not implemented. Remove if not needed.")

# How to use this tool:
# 1. Define YourToolInput with the specific parameters your tool needs.
# 2. Implement the logic in _run (and _arun if needed).
# 3. Instantiate it in your agent orchestrator: `my_custom_tool = YourCustomTool()`
# 4. Add the instance to the list of tools for your AgenteBase.