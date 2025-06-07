from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.tools import PythonREPLTool
from ..tools.api_tool import APIGuaraniTool
from ..tools.documentacion_tool import DocumentacionTool
from ..env import GEMINI_API_KEY
import json
from ..contexto.schema import SCHEMA
# LLM base
llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash"
)

# Descripción para la herramienta Python (análisis)
PYTHON_TOOL_DESC_ENCUESTA = """
Usa esta herramienta para realizar análisis estadístico de encuestas de profesores y materias.
Ejemplo:
encuestas = requests.get('http://localhost:8080/v1/encuestas/profesor/{idprofesor}').json()['data']
NUNCA pegues el contenido completo de la encuesta. Es demasiado largo.
La API está en localhost:8080.
"""

schema_str = json.dumps(SCHEMA, indent=2, ensure_ascii=False) # Use indent for readability, ensure_ascii=False for proper char rendering
escaped_schema_str = schema_str.replace("{", "{{").replace("}", "}}")

# Descripción para la herramienta de documentación
DOCUMENTATION_TOOL_DESC = """
    Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani:
        {escaped_schema_str}
        
        y qué parámetros acepta cada uno. Esta herramienta devuelve la documentación técnica 
        (OpenAPI/Swagger) en formato JSON, que describe todos los endpoints, métodos, parámetros 
        y entidades disponibles en la API. Lee y analiza esta documentación antes de intentar 
        hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los 
        parámetros adecuados. No uses esta herramienta para responder preguntas generales o 
        cuando ya conoces el endpoint y los parámetros necesarios.
        Consideraciones extras del esquema:
Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guaraní y cómo usarlos.
Ejemplo: endpoints de encuestas, parámetros, etc. Devuelve la especificación Swagger/OpenAPI.
"""
def crear_agente_encuestas():
    herramientas = [
                    APIGuaraniTool(), 
                    DocumentacionTool(description=DOCUMENTATION_TOOL_DESC), 
                    PythonREPLTool(description=PYTHON_TOOL_DESC_ENCUESTA)
                 ]
    return initialize_agent(
        herramientas, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
    )

def generar_prompt_encuesta(consulta_refinada):
    return f"""
Analiza los resultados de encuestas según esta consulta:

{consulta_refinada}

Tu respuesta debe:
- Ser clara y sencilla, sin lenguaje técnico.
- Incluir hipótesis o recomendaciones (si es posible).
- Usar comparaciones si hay más de un profesor o materia.
- Detectar si hay sesgos positivos o negativos.
- Determinar si el problema está en la materia o en el profesor.

Ejemplo de análisis:
- "Este profesor recibe calificaciones más bajas en Matemática I, lo cual podría indicar una dificultad con ese curso."
- "Los resultados de encuestas sugieren que esta materia es mal valorada, sin importar quién la dicte."

IMPORTANTE: No pegues las encuestas completas. Accedé por código y resumí los datos.
"""