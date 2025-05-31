from fastapi import APIRouter
from pydantic import BaseModel
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from fastapi import APIRouter
from ..servicios.historia_academica_servicio import calcular_metricas_estudiante

router = APIRouter()

@router.get("/v1/estudiantes/{estudiante_id}/metricas")
def metricas_estudiante(estudiante_id: int):
    return calcular_metricas_estudiante(estudiante_id)