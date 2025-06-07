# ..tools/data_analysis_tool.py
from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

# Define el esquema de entrada si tu herramienta necesita parámetros estructurados
class DataAnalysisInput(BaseModel):
    operation: str = Field(description="Tipo de operación de análisis a realizar (e.g., 'correlacion', 'promedio').")
    data_points: list[float] = Field(description="Lista de puntos de datos para el análisis.")
    # Puedes añadir más campos según la complejidad de tus operaciones
    # data_points_2: Optional[list[float]] = Field(None, description="Segunda lista de puntos de datos para correlación.")


class DataAnalysisTool(BaseTool):
    name = "DataAnalysisTool"
    description = "Útil para realizar cálculos estadísticos y analizar patrones en conjuntos de datos académicos."
    # args_schema: Type[BaseModel] = DataAnalysisInput # Opcional: si quieres un esquema de entrada para tus métodos

    def _run(self, operation: str, data_points: list[float], data_points_2: list[float] = None) -> str:
        """Use the tool."""
        try:
            if operation == "correlacion" and data_points_2 is not None:
                # Aquí iría tu lógica de cálculo de correlación
                # Por ejemplo, una implementación muy básica sin numpy
                if len(data_points) != len(data_points_2) or len(data_points) < 2:
                    return "Error: Los datos para correlación deben tener la misma longitud y al menos dos puntos."

                n = len(data_points)
                sum_xy = sum(x * y for x, y in zip(data_points, data_points_2))
                sum_x = sum(data_points)
                sum_y = sum(data_points_2)
                sum_x2 = sum(x**2 for x in data_points)
                sum_y2 = sum(y**2 for y in data_points_2)

                try:
                    numerator = n * sum_xy - sum_x * sum_y
                    denominator = ((n * sum_x2 - sum_x**2) * (n * sum_y2 - sum_y**2))**0.5
                    if denominator == 0:
                        return "No se puede calcular la correlación debido a varianza cero en uno o ambos conjuntos de datos."
                    correlation = numerator / denominator
                    return f"Una posible correlación para estos datos es: {correlation:.2f}. Esto indica cómo se relacionan los dos conjuntos de datos."
                except Exception as e:
                    return f"Error al calcular la correlación: {e}"

            elif operation == "promedio":
                if not data_points:
                    return "No hay datos para calcular el promedio."
                avg = sum(data_points) / len(data_points)
                return f"El promedio de los datos es: {avg:.2f}."
            # Puedes añadir más operaciones aquí (desviación estándar, etc.)
            else:
                return f"Operación '{operation}' no reconocida o parámetros insuficientes."
        except Exception as e:
            return f"Error en la herramienta de análisis de datos: {e}"

    async def _arun(self, operation: str, data_points: list[float], data_points_2: list[float] = None) -> str:
        """Use the tool asynchronously."""
        # Implementa esto si tu herramienta necesita operaciones asíncronas
        raise NotImplementedError("DataAnalysisTool does not support async yet")