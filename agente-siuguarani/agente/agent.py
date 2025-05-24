# Aquí se define el agente de LangChain

from langchain.agents import initialize_agent, AgentType
from .config import GEMINI_API_KEY
from .system_message import SYSTEM_MESSAGE

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)


llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY, 
    model="gemini-2.0-flash",
)

def crear_agente(herramientas=[]):
    return initialize_agent(herramientas, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, memory=memory)
