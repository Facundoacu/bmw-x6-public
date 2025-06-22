from datetime import datetime
from langchain.tools import BaseTool
from ..agentes.agente_graficos import crear_agente_graficos, generar_prompt_grafico
import requests
import json
from ..routers.incidencia_router import Grafico, Log, agregar_grafico_a_incidencia, agregar_log_a_incidencia
BASE_URL = "http://127.0.0.1:8001/"

class GenerarGraficosTool(BaseTool):
    name: str = "GenerarGraficos"
    description: str = (
        "Genera datos y tipo de gráfico a partir de una consigna usando el agente de gráficos. "
        "Debe recibir por parámetro un dict con 'prompt' y 'incidencia_id'. "
        "Además los guarda en dicha incidencia. "
        "Devuelve un dict con 'data', 'chart_type' y 'name'."
        "Los graficos de barras en el cual se analizan años solo considerar los ultimos 5 años"
        "Para los graficos de Donut,Trata de utilizar los de mayor porcentaje ejemplo un top 5 no todas "
        "En caso de enctonrar un gráfico que no se pueda generar, no insistas con ese tipo de gráfico"
        "Cuando generes los labels, siempre que sean nombres, entendibles por un humano. nunca IDS."
        "ES IMPORTANTE que el JSON tenga comillas dobles para las claves y valores, comillas simples dentro de los string si es necesario."
    )

    def _run(self, str_input: str) -> dict:

        print(f"[DEBUG] Recibiendo input para generar gráfico: {str_input}")
        try:
            input = json.loads(str_input.replace("```", "").replace("json", ""))
        except Exception as e:
            return {"error": f"No se pudo crear el grafico por un error al parsear el INPUT. {e}"}

        prompt = input.get("prompt")
        incidencia_id = input.get("incidencia_id")

        try:
            if not prompt or not incidencia_id:
                raise ValueError("Debes enviar un dict con 'prompt' y 'incidencia_id'.")
            
            agregar_log_a_incidencia(incidencia_id, Log(fecha=datetime.now().isoformat(), texto=f"Generando gráfico de {prompt}"))

            agente = crear_agente_graficos()
            prompt_grafico = generar_prompt_grafico(prompt)

            print(f"[DEBUG] Generando gráfico con el prompt: {prompt_grafico}")

            resultado = agente.run(prompt_grafico)

            if "<error>" in resultado:
                print(f"[DEBUG] Error en el agente de gráficos: {resultado}")
                raise ValueError(resultado.replace("<error>", "").strip())

            print(f"[DEBUG] Resultado del agente de gráficos: {resultado}")
            resultado = json.loads(resultado.replace("json", "").replace('```', ''))  
            if not isinstance(resultado, dict) or 'data' not in resultado or 'chart_type' not in resultado:
                raise ValueError("El agente de gráficos debe devolver un dict con 'data' y 'chart_type'.")
            # Guardar el gráfico en la incidencia
            agregar_grafico_a_incidencia(incidencia_id, self.agenteResultToGrafico(resultado))

            agregar_log_a_incidencia(incidencia_id, Log(fecha=datetime.now().isoformat(), texto=f"Gráfico generado: {prompt}"))

            return "Grafico creado correctamente."
        except Exception as e:
            agregar_log_a_incidencia(incidencia_id, Log(fecha=datetime.now().isoformat(), texto=f"Error en grafico: {prompt}"))
            return f"No se pudo crear el grafico. {e}"

    def agenteResultToGrafico(self, resultado: dict) -> Grafico:
        """
        Convierte el resultado del agente a un objeto Grafico.
        """
        try:
            resultado['labels'] = list(resultado.get("data", {}).keys())
            resultado['datos'] = list(resultado.get("data", {}).values())
            del resultado["data"]
            
            return Grafico(
                datos= resultado.get("datos", []),
                labels= resultado.get("labels", []),
                name= resultado.get("name", ""),
                tipo= resultado.get("chart_type", "")
            )
        except Exception as e:
           
            print(f"[ERROR] Error al convertir el resultado del agente a Grafico: {e}")
            raise ValueError("El resultado del agente debe ser un dict válido para crear un objeto Grafico.") from e




