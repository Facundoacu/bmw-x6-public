# Aquí se definirán las herramientas personalizadas para interactuar con la API

from .tools.documentacion_tool import DocumentacionTool
from langchain.tools import Tool

# Crear instancias de herramientas generales
documentacion_tool = DocumentacionTool()

# Tool de fallback para saludos y mensajes generales

def fallback_tool_func(params):
    print("[DEBUG] Llamando a la herramienta de fallback...", params)

    return None

fallback_tool = Tool(
    name="Busqueda de objetivos",
    func=fallback_tool_func,
    description=(
        "Esta herramienta se usa para guiar la conversacion."
        "La idea es guiarla hacia un objetivo de problematica que el Agente pueda seguir buscando en los datos."
        "Por ejemplo: Buscar profesores con muchos alumnos desaprobados. Buscar alumnso que les va muy mal. Buscar materias que generan trabas"
        
    )
)


# Exporta las tools generales para usarlas en el agente general
TOOLS = [fallback_tool, documentacion_tool]

