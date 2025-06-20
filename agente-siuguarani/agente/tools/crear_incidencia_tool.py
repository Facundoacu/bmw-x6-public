from langchain.tools import Tool
import requests
import json

def crear_incidencia(datos_incidencia: str):
    try:
        payload = json.loads(datos_incidencia)
        print(payload)
        response = requests.post("http://localhost:8000/incidencia/crear-incidencia", json=payload)
        print(response.status_code)
        print(response.text)
        return f"Respuesta del servidor: {response.status_code} - {response.text}"
    except Exception as e:
        print("Fallo el post")
        return f"Error al crear la incidencia: {str(e)}"

def CrearIncidenciaTool():
    return Tool(
        name="crear_incidencia",
        func=crear_incidencia,
        description=(
            "Usa esta herramienta para crear una incidencia. "
            "Debes pasar un string JSON con los siguientes campos: "
            "- id (que sea el chat_id)"
            "- nombre (breve título de la incidencia)"
            "- target (componente afectado)"
            "- comentario (detalle breve de la situación)"
            "- estado (Activa/Inactiva)"
        )
    )