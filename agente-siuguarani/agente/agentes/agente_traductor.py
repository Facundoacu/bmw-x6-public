from langchain.agents import initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from langchain_google_genai import ChatGoogleGenerativeAI
from ..env import GEMINI_API_KEY

# System message para el traductor
TRADUCTOR_SYSTEM_MESSAGE = """
Eres un agente traductor de consultas para el agente especializado académico.

Tu tarea es recibir una consulta en lenguaje natural y traducirla a una forma clara, precisa y técnica que el agente especializado pueda entender y procesar correctamente.

- Si la consulta es demasiado genérica, ambigua o no se puede traducir de forma útil, responde únicamente con <error>: seguido de una breve descripción del problema.
- Si la consulta es válida y puede ser traducida, responde únicamente con <traduccion>: seguido de la consulta traducida, sin agregar explicaciones ni texto adicional.
  La traduccion puede contener datos extras, por ejemplo, si se piden materias, la traduccion puede indicar que se quiere el NOMBRE de las materias.
  Si se quieren profesores, la traduccion puede indicar que se quiere el NOMBRE y apellido de los profesores. ETC.

- No agregues saludos, ni comentarios, ni ningún texto fuera de los formatos indicados.

Ejemplos:
Usuario: "Quiero saber sobre materias."
Respuesta: <error>:La consulta es demasiado genérica, por favor especifica qué información necesitas sobre las materias.

Usuario: "¿Cuántos alumnos aprobaron Matemática I en 2023?"
Respuesta: <traduccion>:Cantidad de alumnos que aprobaron la materia Matemática I en el año 2023.

Usuario: "¿Qué materias tienen más de 50% de desaprobados?"
Respuesta: <traduccion>:Nombre de las materias con más del 50% de desaprobados en toda la historia academica.
"""

# Configuración del modelo LLM y memoria
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash",
)

def crear_agente_traductor():
    return initialize_agent(
        [],
        llm,
        agent=AgentType.OPENAI_FUNCTIONS,
        handle_parsing_errors=True,
        verbose=True,
        agent_kwargs={
            "system_message": TRADUCTOR_SYSTEM_MESSAGE,
        }
    )

def crear_prompt_traductor(consulta_usuario: str) -> str:

    return f"system_message: {TRADUCTOR_SYSTEM_MESSAGE} \nUsuario: {consulta_usuario}"
