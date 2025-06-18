from langchain.tools import Tool
import requests

def crear_incidencia(datos_incidencia: str):
    try:
        payload = json.loads(datos_incidencia)
        response = requests.post("http://127.0.0.1:8000/incidencias", json=payload)
        return f"Respuesta del servidor: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Error al crear la incidencia: {str(e)}"

def CrearIncidenciaTool():
    return Tool(
        name="crear_incidencia",
        func=crear_incidencia,
        description=(
            "Usa esta herramienta para crear una incidencia. "
            "Debes pasar un string JSON con los siguientes campos: "
            "id, nombre, target, comentario, estado."
        )
    )