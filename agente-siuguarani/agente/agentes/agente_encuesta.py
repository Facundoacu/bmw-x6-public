from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from ..tools.api_tool import APIGuaraniTool
from ..tools.documentacion_tool import DocumentacionTool
from langchain_experimental.tools import PythonREPLTool
from ..env import GEMINI_API_KEY
import json
from ..contexto.schema import SCHEMA

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash"
)

PYTHON_TOOL_DESC_ENCUESTA = """
Usa esta herramienta para realizar análisis estadístico de encuestas de profesores y materias.
Ejemplo de llamada:
encuestas = requests.get('http://localhost:8080/v1/encuestas/profesor/{idprofesor}').json()['data']
NUNCA intentes pegar el contenido de encuesta en el codigo, ya que es muy grande.
La API esta en localhost:8080

Nunca pegues todo el JSON de la respuesta, es demasiado. Solo accede a los datos por código.
"""

DOCUMENTATION_TOOL_DESC = """
Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani:
        {escaped_schema_str}
        
        y qué parámetros acepta cada uno. Esta herramienta devuelve la documentación técnica 
        (OpenAPI/Swagger) en formato JSON, que describe todos los endpoints, métodos, parámetros 
        y entidades disponibles en la API. Lee y analiza esta documentación antes de intentar 
        hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los 
        parámetros adecuados. No uses esta herramienta para responder preguntas generales o 
        cuando ya conoces el endpoint y los parámetros necesarios.
        
        un profesor tiene mala calificacion en general cuando su promedio es mejor a 2.5
        las encuestas tienen 5 campos de 1 a 5, donde 1 es malo y 5 es bueno: estasc son calificaciones dadas por alumnos.
Esta herramienta describe los endpoints de la API. Usa esto para saber cómo consultar encuestas por profesor o materia.
"""
""""
def crear_agente_encuesta():
    herramientas = [
        APIGuaraniTool(),
        DocumentacionTool(description=DOCUMENTATION_TOOL_DESC),
        PythonREPLTool(description=PYTHON_TOOL_DESC_ENCUESTA)
    ]
    
    return initialize_agent(
        herramientas, 
        llm, 
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION
    )"""
# Herramienta para obtener métricas de un profesor
def obtener_metricas_profesor(profesor_id: str):
    url = f"http://localhost:8080/v1/encuestas/profesor/{profesor_id}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"No se pudo obtener información del profesor {profesor_id}"}

# Herramienta para obtener métricas de una materia
def obtener_metricas_materia(materia_id: str):
    url = f"http://localhost:8080/v1/encuestas/materia/{materia_id}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"No se pudo obtener información de la materia {materia_id}"}

# Crear el agente de encuestas
def crear_agente_encuesta():  # Cambia si usás otro modelo

    herramientas = [
                    APIGuaraniTool(), 
                    DocumentacionTool(description=DOCUMENTRATION_TOOL_DESC), 
                    PythonREPLTool(description=PYTHON_TOOL_DESC)
    ]
    return initialize_agent(
        herramientas, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
    )

def generar_prompt_encuesta(consulta_refinada):
    return f"""
    Analiza los resultados de las encuestas según la siguiente consulta del usuario:

    {consulta_refinada}

    Asegúrate de dar un análisis final sencillo, claro, sin lenguaje técnico de la API. Da posibles hipótesis o recomendaciones.
    Por ejemplo: si un profesor tiene peores resultados en cierta materia, podrías sugerir revisar ese curso.
    Otro ejemplo: si un profesor tiene una nota baja en general, podrias revisar otras materias que dicta para ver si es un problema general o específico de una materia.
             Puedes realizar análisis como:
    - Ranking de calificaciones de profesores
    - Detección de sesgos positivos o negativos
    - Comparar si un profesor enseña mejor en una materia que en otra
    - Detectar si el problema está en la materia o en el docente
    
    """