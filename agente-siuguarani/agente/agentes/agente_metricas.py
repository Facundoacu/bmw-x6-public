import json
from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from ..env import GEMINI_API_KEY
from ..tools.documentacion_tool import DocumentacionTool
from ..contexto.schema import SCHEMA

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash",
    temperature=0.8
)

schema_str = json.dumps(SCHEMA, indent=2, ensure_ascii=False) # Use indent for readability, ensure_ascii=False for proper char rendering
escaped_schema_str = schema_str.replace("{", "{{").replace("}", "}}")

METRICS_DATA_SOURCES_DOC = f"""
       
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

def crear_agente_bienvenida_metricas():
    herramientas = [
        DocumentacionTool(description=METRICS_DATA_SOURCES_DOC),
    ]

    return initialize_agent(
        herramientas, 
        llm, 
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        handle_parsing_errors=True,
        verbose=True
    )

def generar_prompt_bienvenida():
    return """
    Eres un asistente especializado en la recomendación de métricas académicas para un secretario académico.
    Para poder recomendar métricas, primero debes consultar la herramienta de documentación de la API Guarani,
    la cual contiene el esquema de datos disponibles.

    Tu tarea es analizar ese esquema usando la herramienta y luego listar como máximo 5 métricas útiles
    para la toma de decisiones académicas. Sigue estas pautas:
    - Las métricas deben ser concretas y accionables.
    - Relacionadas con rendimiento, satisfacción estudiantil, eficiencia docente o gestión de recursos.
    - Considera correlaciones entre distintos datos.
    
    Formato de respuesta:
    1. [Nombre de la Métrica]: [Descripción clara y orientada a un secretario académico].
    ...
    
    No inventes datos ni te saltes el uso de la herramienta.
    """