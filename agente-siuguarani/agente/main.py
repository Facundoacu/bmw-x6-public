# Punto de entrada principal

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agente.agent import crear_agente
from agente.all_tools import TOOLS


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

