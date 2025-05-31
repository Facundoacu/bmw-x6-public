# routers/probar_router.py
from fastapi import APIRouter
from pydantic import BaseModel
from agente.tools.api_tool import APIGuaraniTool

router = APIRouter()

class ProbarInput(BaseModel):
    url: str
    query_params: dict = {}

@router.post("/probar/guarani")
def probar_guarani(input: ProbarInput):
    herramienta = APIGuaraniTool()
    resultado = herramienta._run({
        "url": input.url,
        "query_params": input.query_params
    })
    return {"resultado": resultado}