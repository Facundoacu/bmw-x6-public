# Agente general que interactúa con el usuario para definir estrategias

from langchain.agents import initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from langchain_google_genai import ChatGoogleGenerativeAI
from ..env import GEMINI_API_KEY
from ..tools.documentacion_tool import DocumentacionTool
from ..contexto.schema import SCHEMA
# Configuración del modelo LLM y memoria
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.0-flash",
)

def crear_agente_general(memoria):
    return initialize_agent(
        [], 
        llm, 
        agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION, 
        handle_parsing_errors=True,
        memory=memoria
    )