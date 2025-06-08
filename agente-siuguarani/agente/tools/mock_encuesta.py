from langchain.tools import Tool
from ..contexto.encuesta_mock import ENCUESTAS_MOCK
import json

def get_mock_encuestas(input_str: str) -> str:
    try:
        params = json.loads(input_str)
    except json.JSONDecodeError:
        return json.dumps({"error": "Input debe ser un JSON con claves como 'id_profesor' o 'nombre_profesor''id_materia'"})

    filtradas = ENCUESTAS_MOCK

    if "id_profesor" in params:
        filtradas = [e for e in filtradas if e["id_profesor"] == params["id_profesor"]]
    if "id_materia" in params:
        filtradas = [e for e in filtradas if e["id_materia"] == params["id_materia"]]
    if "nombre_profesor" in params:
        filtradas = [e for e in filtradas if e["profesor"].lower() == params["nombre_profesor"].lower()]

    return json.dumps(filtradas, indent=2, ensure_ascii=False)

MockEncuestaTool = Tool.from_function(
    name="MockEncuestaTool",
    description=(
        "Devuelve encuestas hardcodeadas para análisis. "
        "Usa esta herramienta SOLO para simular resultados de encuestas sin consultar la API. "
        "Ideal para pruebas, prototipos o entornos sin conexión. "
        "Los resultados se devuelven en JSON, listos para analizar. "
        "Puedes agrupar por profesor, materia o variable (respeto, puntualidad, etc.)."
    ),
    func=get_mock_encuestas
)