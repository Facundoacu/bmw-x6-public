import requests
from typing import List
from pydantic import BaseModel
import statistics

def calcular_metricas_estudiante(estudiante_id: int) -> dict:
    # Simulación: obtené de la base según estudiante_id
    registros = [RegistroAcademico(**r) for r in BASE_HISTORIA]
    notas = [r.nota for r in registros]
    promedio = round(statistics.mean(notas), 2) if notas else 0
    cantidad_aprobadas = sum(1 for r in registros if r.aprobada)
    return {
        "promedio_general": promedio,
        "materias_aprobadas": cantidad_aprobadas,
        "total_materias": len(notas)
    }