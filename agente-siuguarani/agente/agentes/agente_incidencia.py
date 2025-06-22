import json
from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from ..env import GEMINI_API_KEY
from ..tools.api_tool import APIGuaraniTool
from ..tools.crear_incidencia_tool import CrearIncidenciaTool
from ..tools.documentacion_tool import DocumentacionTool
from langchain_experimental.tools import PythonREPLTool
from ..contexto.schema import SCHEMA
from ..tools.generar_graficos_tool import GenerarGraficosTool
from agente.tools.analisis_complejo_tool import AnalisisComplejoTool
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
        {escaped_schema_str}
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

def crear_agente_incidencia():
    herramientas = [
        APIGuaraniTool(),
        DocumentacionTool(description=DOCUMENTRATION_TOOL_DESC),
        PythonREPLTool(description=PYTHON_TOOL_DESC),
        CrearIncidenciaTool(),
        GenerarGraficosTool(),
        AnalisisComplejoTool(),
    ]
    return initialize_agent(
        herramientas, 
        llm, 
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
        verbose=True,
        handle_parsing_errors=True,
    )


def generar_prompt_incidencia(consulta_usuario):
    return f"""
        Sos un agente inteligente encargado de crear incidencias a partir de la información brindada por el usuario.
        Tu objetivo es interpretar la consulta del usuario y
        
        IMPORTANTISIMO SEGUIR LOS 3 PASOS Y NO TERMINAR HASTA QUE SE CUMPLAN LOS 3 PASOS CON LA ENTRADA UNICA DEL USUARIO
        
        
        1. Crear la incidencia correspondiente. con la tool CrearIncidenciaTool. IMPORTANTE: EL IDENTIFICADOR DE INCIDENCIA ES EL _ID CREADO POR MONGODB, EL CAMPO ID QUE TENES QUE ENVIAR PARA CREARLA ES SOLO DECORATIVO.
        2. Una vez creada la incidencia, realiza un ANÁLISIS PROFUNDO de los datos. 
        PARA REALIZAR ESTE ANALISIS, utiliza la herramienta 'PythonREPLTool' para ejecutar código Python que te permita obtener y procesar los datos
        relacionados a la incidencia creada. Piensa en causas, consecuencias, patrones, 
        comparaciones, profesores, materias, historias academicas, abandonos, 
        promedios, alumnos, etc.

        La idea de este analisis es que no sean muchos numeros, si no texto en lenguaje natural explicando la situacion, causas, consecuencias, 
        formas de mejorar la situacion 

        Este analisis profundo debe ser un texto extenso que explique y busque detalladamente en cosas mencionadas previamente.
        Una vez obtenido el análisis, debes enviarlo a la herramienta AnalisisComplejoTool,
        que se encargará de procesar el análisis y generar un informe detallado.

        ES IMPORTANTE que el analisis lo guardes en ESPAÑOL.

        3. Luego, GENERA al menos DOS GRÁFICOS relevantes usando la herramienta 'GenerarGraficosTool'. Cada gráfico debe aportar valor al análisis y estar justificado por la situación de la incidencia.
        
        IMPORTANTE: LOS GRAFICOS DEBEN SER RELEVANTES, Si un grafico no obtuvo resultados relevantes (por ejemplo todo 0), hay que intentar con otro. Y NO REDUNDANTES ENTRE SI, por ejemplo, no crees dos graficos de indice de desaprobados por materia.
        ES INTERESANTE analizar datos en periodo de tiempo (Por ejemplo, año academico de la materia, o año de la desaprobacion de examenes.)     

        Consulta del usuario: {consulta_usuario}
        """

