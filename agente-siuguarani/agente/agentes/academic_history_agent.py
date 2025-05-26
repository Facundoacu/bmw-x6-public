# Agente especializado en el endpoint de historia-academica

import json
from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from ..config import GEMINI_API_KEY
from ..tools.api_tool import APIGuaraniTool
from ..tools.documentacion_tool import DocumentacionTool
from langchain_experimental.tools import PythonREPLTool
from ..contexto.schema import SCHEMA


# Configuración del modelo LLM
llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash",
)

PYTHON_TOOL_DESC = """
Usa esta herramienta para ejecutar código Python relacionado a la consulta que te hizo el Usuario, 
SOLO USA ESTA HERREAMIENTA si necesitas razonar logica relacionada a la historia_academica, en el codigo generado realiza el llamado, por ej:
historia_academica = requests.get('http://localhost:8080/v1/estudiante/historia-academica', params= ).json()['data']
NUNCA intentes pegar el contenido de historia_academica en el codigo, ya que es muy grande.
La API esta en localhost:8080
"""


# Convert SCHEMA to a JSON string and escape curly braces for LangChain's template engine
# This prevents LangChain from interpreting parts of the schema as template variables.
schema_str = json.dumps(SCHEMA, indent=2, ensure_ascii=False) # Use indent for readability, ensure_ascii=False for proper char rendering
escaped_schema_str = schema_str.replace("{", "{{").replace("}", "}}")


DOCUMENTRATION_TOOL_DESC = f"""
       
        Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani:
        {escaped_schema_str}
        
        y qué parámetros acepta cada uno. Esta herramienta devuelve la documentación técnica 
        (OpenAPI/Swagger) en formato JSON, que describe todos los endpoints, métodos, parámetros 
        y entidades disponibles en la API. Lee y analiza esta documentación antes de intentar 
        hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los 
        parámetros adecuados. No uses esta herramienta para responder preguntas generales o 
        cuando ya conoces el endpoint y los parámetros necesarios.
        Consideraciones extras del esquema:
        Se Aprueba con 4 o mas.
        La historia academica, representa examenes de cursadas y examenes finales. si la historia academica tiene id_cursa, es de una cursada, si no de un examen final."""




def crear_agente_historia_academica():
    herramientas = [APIGuaraniTool(), DocumentacionTool(description=DOCUMENTRATION_TOOL_DESC), PythonREPLTool(description=PYTHON_TOOL_DESC)]
    return initialize_agent(
        herramientas, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
    )


def generar_prompt(consulta_refinada):
    return f"""
    Es IMPORTANTE que en la respuesta, ademas del resultado, expliques el razonamiento exacto que seguiste, 
    SIN dar informacion tecnica de la API y base de datos, es para un usuario que no entiende de eso,
    Pero si dar un Analisis final con coclusiones y posibles pasos para seguir analizando el problema
    
    {consulta_refinada}
    
    
    """
