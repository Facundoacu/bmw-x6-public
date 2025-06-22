from datetime import datetime
from langchain.tools import BaseTool
import json
from ..routers.incidencia_router import Log, actualizar_analisis_incidencia, agregar_log_a_incidencia

class AnalisisComplejoTool(BaseTool):
    name: str = "AnalisisComplejo"
    description: str = (
        "Inserta un análisis complejo en la incidencia correspondiente. "
        "Recibe un string JSON con 'analisis' (texto del análisis) y 'incidencia_id'. "
        "El análisis se guarda como un log en la incidencia en MongoDB."
        "Asegúrate de que el JSON esté bien formado y contenga ambos campos."
    )

    def _run(self, str_input: str) -> str:
        print(f"[DEBUG] Recibiendo input para análisis complejo: {str_input}")
        try:
            input = json.loads(str_input.replace("```", "").replace("json", "").strip())
        except Exception as e:
            return f"No se pudo guardar el análisis por un error al parsear el INPUT. {e}"

        analisis = input.get("analisis")
        incidencia_id = input.get("incidencia_id")

        try:
            if not analisis or not incidencia_id:
                raise ValueError("Debes enviar un dict con 'analisis' y 'incidencia_id'.")

            # Agregar log de análisis
            log_analisis = Log(fecha=datetime.now().isoformat(), texto=f"Análisis complejo: {analisis}")
            # Actualizar el análisis en la incidencia
            agregar_log_a_incidencia(incidencia_id, log_analisis)
            actualizar_analisis_incidencia(incidencia_id, analisis)
            return "Análisis guardado correctamente en la incidencia."
        except Exception as e:
            return f"No se pudo guardar el análisis. {e}"
