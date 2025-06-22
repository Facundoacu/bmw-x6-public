from langchain.tools import Tool
from agente.db.db_incidencia import guardar_incidencia_en_db
from ..routers.incidencia_router import agregar_log_a_incidencia
import requests
import json

def crear_incidencia(datos_incidencia: str):
    try:
        payload = json.loads(datos_incidencia)
        incidencia_guardada = guardar_incidencia_en_db(payload)
        agregar_log_a_incidencia(incidencia_guardada, Log(fecha=datetime.now().isoformat(), texto=f"Creando la incidencia"))
        return f"Incidencia creada con éxito: {json.dumps(incidencia_guardada, ensure_ascii=False)}"
    except Exception as e:
        print("Error al guardar en MongoDB:", e)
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
            "- target (componente afectado por ejemplo si la incidencia trata sobre materias el target es 'Materia', si trata sobre una materia en particular sera el nombre de la materia)"
            "- comentario (detalle breve de la situación)"
            "- Analsis: un texto complejo que explique todo el analisis realizado, datos consultados, pasos a seguir, posibles soluciones. etc."
            "- estado (Activa/Inactiva)"
        )
    )