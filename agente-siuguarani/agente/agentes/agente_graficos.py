# Agente especializado en generación de datos para gráficos usando la API Guaraní

import json
from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from ..env import GEMINI_API_KEY
from ..tools.api_tool import APIGuaraniTool
from langchain_experimental.tools import PythonREPLTool
from ..tools.documentacion_tool import DocumentacionTool

# Configuración del modelo LLM
llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash"
)

documentacion_tool_desc = f"""
Usa esta herramienta SOLO cuando necesites saber qué endpoints existen en la API Guarani:


Lee y analiza esta documentación antes de intentar hacer cualquier consulta de datos para asegurarte de usar el endpoint correcto y los parámetros adecuados.
"""




PYTHON_TOOL_DESC = """
Usa esta herramienta para generar y ejecutar código Python que obtenga y procese los datos necesarios para el gráfico solicitado.
NUNCA SIMULES DATOS, realiza llamados a la api EJ: (previamente habiendo consultado la documentación):
historia_academica = requests.get('http://localhost:8080/v1/estudiante/historia-academica).json()['data']
NUNCA intentes pegar el contenido de historia_academica en el codigo, ya que es muy grande.
La API esta en localhost:8080
IMPORTANTE: SOLO REALIZA LLAMADOS A LA API SOBRE ENDPOINTS QUE HAYAS VERIFICADO PREVIAMENTE QUE EXISTEN CON LA HERRAMIENTA DE DOCUMENTACION
IMPORTANTE: NO REALICES LLAMADOS EN FORS LARGOS, ES PREFERIBLE QUE CONSULTES TODOS LOS DATOS SIN FILTRAR Y LOS ITERES EN EL CÓDIGO,
LOS PARAMETROS SIEMPRE SON QUERY PARAMS, ejemplo: requests.get('http://localhost:8080/v1/estudiante/historia-academica', params=queryParamsDict).json()['data']


IMPORTANTE: El resultado debe ser un dict con dos claves: 'data' (dict label: valor) y 'chart_type' ('bar', 'line' o 'doughnut').


"""

def crear_agente_graficos():
    herramientas = [
        APIGuaraniTool(),
        DocumentacionTool(description=documentacion_tool_desc),
        PythonREPLTool(description=PYTHON_TOOL_DESC)
    ]
    return initialize_agent(
        herramientas, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True, handle_parsing_errors=True,
    )

def generar_prompt_grafico(consigna):
    return f"""
    Tu tarea es generar los datos para un gráfico a partir de la siguiente consigna del usuario:
    {consigna}

    - Usa la herramienta de documentación para verificar los endpoints y parámetros disponibles SIEMPRE.
    - Consulta la API Guaraní si es necesario.
    - Procesa los datos usando Python SIEMRPE. NUNCA SIMULES DATOS, SIEMPRE USA LA API DEL GUARANI PARA OBTENERLOS DESDE PYTHON.
    - El resultado debe ser un dict con dos claves: "data" (dict label: valor) , "chart_type" ("bar", "line" o "doughnut"). y "name" (obligatorio, en español, una breve nombre1 de el grafico.).
    - IMPORTANTE si no pudiste obtener un resultado relevante (por ejemplo, todos los datos son nulos o no hay suficientes datos), responde con <error>: no se pudo generar un grafico relevante
    - IMPORTANTE. LA RESPUESTA DEBE SER UN JSON VALIDO, LOS JSON USAN COMILLAS DOBLE PARA LAS CLAVES Y VALORES, NO COMILLAS SIMPLES.
      """
