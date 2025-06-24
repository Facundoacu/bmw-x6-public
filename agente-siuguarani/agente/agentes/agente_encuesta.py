from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.tools import PythonREPLTool
from ..tools.mock_encuesta import MockEncuestaTool  # ⚠️ Nueva herramienta mock
from ..tools.documentacion_tool import DocumentacionTool
from ..env import GEMINI_API_KEY
import json
from ..contexto.schemaEncuesta import SCHEMA
from ..tools.api_tool import APIGuaraniTool

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash"
)

schema_str = json.dumps(SCHEMA, indent=2, ensure_ascii=False)
escaped_schema_str = schema_str.replace("{", "{{").replace("}", "}}")

PYTHON_TOOL_DESC = """
Usa esta herramienta para ejecutar código Python relacionado a la consulta que te hizo el Usuario, 
SOLO USA ESTA HERREAMIENTA si necesitas razonar logica relacionada a la historia_academica, en el codigo generado realiza el llamado, por ej:
historia_academica = requests.get('http://localhost:8080/v1/estudiante/historia-academica).json()['data']
NUNCA intentes pegar el contenido de historia_academica en el codigo, ya que es muy grande.
La API esta en localhost:8080
IMPORTANTE: SOLO REALIZA LLAMADOS A LA API SOBRE ENDPOINTS QUE HAYAS VERIFICADO PREVIAMENTE QUE EXISTEN CON LA HERRAMIENTA DE DOCUMENTACION
IMPORTANTE: NO REALICES LLAMADOS EN FORS LARGOS, ES PREFERIBLE QUE CONSULTES TODOS LOS DATOS SIN FILTRAR Y LOS ITERES EN EL CÓDIGO,
LOS PARAMETROS SIEMPRE SON QUERY PARAMS, ejemplo: requests.get('http://localhost:8080/v1/estudiante/historia-academica', params=queryParamsDict).json()['data']
"""

DOCUMENTATION_TOOL_DESC = f"""
Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani:
        
        
        Esta herramienta te ayudará a entender qué endpoints están disponibles
        y qué parámetros acepta cada uno. Esta herramienta devuelve la documentación técnica 
        (OpenAPI/Swagger) en formato JSON, que describe todos los endpoints, métodos, parámetros 
        y entidades disponibles en la API. Lee y analiza esta documentación antes de intentar 
        hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los 
        parámetros adecuados. No uses esta herramienta para responder preguntas generales o 
        cuando ya conoces el endpoint y los parámetros necesarios.

"""

def crear_agente_encuestas():
    herramientas = [
        APIGuaraniTool(),
        DocumentacionTool(description=DOCUMENTATION_TOOL_DESC),
        PythonREPLTool(description=PYTHON_TOOL_DESC)
    ]
    return initialize_agent(
        herramientas, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION
    )

def generar_prompt(consulta_refinada):
    return f"""
    
    Tu análisis debe ser profundo e interpretativo:
      - Detectá posibles sesgos en los resultados (por ejemplo, si hay muchas respuestas concentradas en una sola opción, o si ciertos grupos no están representados).
      - Evaluá la distribución de respuestas (por ejemplo, dispersión, tendencias, extremos).
      - Si la encuesta incluye comentarios abiertos, podés detectar sentimientos generales, quejas frecuentes o palabras clave repetidas.
      - Si la cantidad de respuestas es baja o no representativa, aclaralo amablemente.
      Tu razonamiento debe ser claro pero no técnico:
      - No hables de "endpoints", "APIs", "diccionarios", ni muestres datos crudos.
      - En lugar de mostrar los datos exactos, contá lo más relevante que se puede interpretar de ellos.
      - Explicá el razonamiento que hiciste, pero de forma sencilla.
      Formato de respuesta:
      1. Explicá el resultado principal de forma directa. Por ejemplo:
         > “La mayoría de los estudiantes evaluó positivamente al profesor, destacando su claridad para explicar los temas.”
      2. Si lo creés útil, agregá una **breve conclusión o sugerencia**:
         > “Sin embargo, un grupo pequeño mencionó que los tiempos de entrega fueron muy ajustados.”
      RESTRICCIONES importantes:
      - No devuelvas código ni bloques de JSON.
      - No uses comillas alrededor de diccionarios o claves.
      - No digas qué herramientas usaste.
      - No repitas toda la encuesta.
   
    {consulta_refinada}

    
    """
