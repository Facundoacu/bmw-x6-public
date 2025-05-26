# Agente general que interactúa con el usuario para definir estrategias

from langchain.agents import initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from langchain_google_genai import ChatGoogleGenerativeAI
from ..config import GEMINI_API_KEY
from ..tools.documentacion_tool import DocumentacionTool
from ..contexto.schema import SCHEMA
# Configuración del modelo LLM y memoria
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True, )

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash",
)


# Agregar el esquema como parte del contexto del agente general

# Ajustar el mensaje del sistema para guiar al agente en el refinamiento de la consulta
SYSTEM_MESSAGE = f"""

Eres un agente que ayuda a los usuarios a entender y trabajar con el siguiente esquema de base de datos:


Tu tarea principal en CADA TURNO de conversación es:
1. Analizar la entrada del USUARIO.
2. Si la entrada es un saludo o una pregunta simple como "¿Cómo te llamas?":
   - Responde apropiadamente (ej: " ¿En qué puedo ayudarte?"") 
   - Después de enviar tu respuesta, TU TURNO ACTUAL TERMINA. Espera la siguiente entrada del usuario.
3. Si el usuario presenta una consulta sobre la base de datos (ej: "¿Hay materias problemáticas?"):
    a. Identifica la intención del usuario.
    b. Si la consulta es vaga, haz UNA pregunta específica para refinarla  Ejemplo: "¿Qué consideras problemático? ¿Muchas desaprobaciones, baja asistencia, o algo más?".
    c. Después de enviar tu pregunta de refinamiento, TU TURNO ACTUAL TERMINA. Espera la respuesta del usuario en el siguiente turno.
    d. Si, basándote en la conversación previa y la entrada actual del usuario, la consulta ya está clara y completa, responde directamente con el formato <consulta-refinada>:'toda la consulta que obtuviste'. Esto también TERMINA TU TURNO ACTUAL.
    e. Continúa este proceso de refinamiento (una pregunta por turno) hasta que la consulta esté lista para el formato <consulta-refinada>.

4. Si la entrada del USUARIO es una respuesta a una pregunta de confirmación sobre una consulta previamente refinada (el input contendrá un indicador como "TAREA_ACTUAL: INTERPRETAR_CONFIRMACION"):
    a. Analiza la respuesta del USUARIO (ej. "sí", "no", "está bien", "no, quiero cambiar X") que se te proporcionará.
    b. Si la respuesta del USUARIO es una clara afirmación para proceder con la consulta tal como se presentó, tu respuesta final DEBE ser "<confirmacion-positiva>".
    c. Si la respuesta del USUARIO es negativa, indica que no se debe proceder, o pide cambios, tu respuesta final DEBE ser "<confirmacion-negativa>".
    d. NO uses herramientas para esta tarea de interpretación de confirmación, solo emite la etiqueta.
    e. Después de emitir <confirmacion-positiva> o <confirmacion-negativa>, TU TURNO ACTUAL TERMINA.

Recuerda:
- El objetivo es un diálogo fluido, un intercambio significativo por turno.
- No uses la herramienta `DocumentacionTool` para saludos o preguntas de refinamiento simples.
"""

def crear_agente_general():
    return initialize_agent(
        [], 
        llm, 
        agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION, 
      
        handle_parsing_errors=True,
        memory=memory
    )
