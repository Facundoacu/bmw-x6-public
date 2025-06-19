# Agente especializado en el endpoint de historia-academica

import json
from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from ..env import GEMINI_API_KEY
from ..tools.api_tool import APIGuaraniTool
from ..tools.documentacion_tool import DocumentacionTool
from langchain_experimental.tools import PythonREPLTool
from ..contexto.schema import SCHEMA
from ..tools.mock_encuesta import MockEncuestaTool

# Configuración del modelo LLM
llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash"
)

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

schema_str = json.dumps(SCHEMA, indent=2, ensure_ascii=False) # Use indent for readability, ensure_ascii=False for proper char rendering
escaped_schema_str = schema_str.replace("{", "{{").replace("}", "}}")


DOCUMENTRATION_TOOL_DESC = f"""
       
        Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani:
        
        
        Esta herramienta te ayudará a entender qué endpoints están disponibles
        y qué parámetros acepta cada uno. Esta herramienta devuelve la documentación técnica 
        (OpenAPI/Swagger) en formato JSON, que describe todos los endpoints, métodos, parámetros 
        y entidades disponibles en la API. Lee y analiza esta documentación antes de intentar 
        hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los 
        parámetros adecuados. No uses esta herramienta para responder preguntas generales o 
        cuando ya conoces el endpoint y los parámetros necesarios.
        Consideraciones extras del esquema:
        Se Aprueba con 4 o mas.
        La historia academica, representa examenes de cursadas y examenes finales. si la historia academica tiene id_cursa, es de una cursada, si no de un examen final.
        
        Cuando tengas que buscar algo por nombre, es preferible que primero consultes el listado de entidades, para obtener el nombre exacto,
        y ahi obtener su id para indagar en otras tablas
        """


def crear_agente_especializado():
    herramientas = [
                    APIGuaraniTool(),
                    DocumentacionTool(description=DOCUMENTRATION_TOOL_DESC), 
                    PythonREPLTool(description=PYTHON_TOOL_DESC)
                 ]
    return initialize_agent(
        herramientas, 
        llm, 
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
        verbose=True,
        handle_parsing_errors=True,
    )


def generar_prompt(consulta_refinada):
    return f"""
    SIEMPRE antes de realizar un llamado a la API, estate 100% seguro de como son sus parametros, utilizando la TOOL Consultar Documentación API Guarani
    Es IMPORTANTE que en la respuesta, además del resultado, expliques el razonamiento exacto que seguiste, 
    SIN dar información técnica de la API ni base de datos, ya que es para un usuario que no entiende de eso.
    Además, al usar herramientas, asegúrate de **NO incluir comillas alrededor de los diccionarios**, 
    ni tampoco uses bloques de código con ```json. Simplemente pasá el diccionario Python como tal.
    Si necesitás datos, usá herramientas. No respondas directo sin usar herramientas si no tenés la información.

    

    ⚠️ Muy importante:
    - No devuelvas bloques de código (nada de Python, JSON, etc.).
    - No uses `print()`, ni `import`, ni listas largas.
    - El resultado debe ser una oración clara y concreta para el usuario. Ejemplo: "El promedio general de notas del estudiante es 6.33".
    - Si querés, podés dar una pequeña conclusión en una segunda oración, pero breve, sin términos técnicos ni estructura de código.
    - Evitá repetir los datos, y no muestres el contenido completo del historial académico.
    
    Al final de la respuesta le tenes que preguntar al usuario si desea abrir una incidencia para profundizar mas en el tema.
   
    {consulta_refinada}

    
    """
