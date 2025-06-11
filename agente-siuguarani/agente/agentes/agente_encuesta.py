from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.tools import PythonREPLTool
from ..tools.mock_encuesta import MockEncuestaTool  # ⚠️ Nueva herramienta mock
from ..tools.documentacion_tool import DocumentacionTool
from ..env import GEMINI_API_KEY
import json
from ..contexto.schemaEncuesta import SCHEMA

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash"
)

schema_str = json.dumps(SCHEMA, indent=2, ensure_ascii=False)
escaped_schema_str = schema_str.replace("{", "{{").replace("}", "}}")

DOCUMENTATION_TOOL_DESC = f"""
Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la no uses lo de la API utiliza lo de mockEncuestaTool y cómo usarlos.
{escaped_schema_str}

"""

def crear_agente_encuestas():
    herramientas = [
        MockEncuestaTool,
        DocumentacionTool(description=DOCUMENTATION_TOOL_DESC),
        PythonREPLTool(description="Herramienta para análisis estadístico con Python.")
    ]
    return initialize_agent(
        herramientas, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION
    )