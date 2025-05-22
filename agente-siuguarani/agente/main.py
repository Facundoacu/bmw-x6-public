# Punto de entrada principal

from agente.agent import crear_agente
from agente.tools import TOOLS
from langchain.tools import Tool


if __name__ == "__main__":
    agente = crear_agente(TOOLS)
    while True:
        user_input = input("Usuario: ")
        if user_input.lower() in ["salir", "exit", "quit"]:
            break
        try:
            respuesta = agente.invoke({"input": user_input})
            print("Agente:", respuesta)
        except Exception as e:
            print(e)

