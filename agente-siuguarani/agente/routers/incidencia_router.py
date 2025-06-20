from fastapi import APIRouter, Query
from typing import Optional
from agente.db.db_incidencia import get_db
from pydantic import BaseModel

incidencia_router = APIRouter()

class Incidencia(BaseModel):
    id: str
    nombre: str
    target: str
    comentario: str
    estado: str

@incidencia_router.post("/incidencia/crear-incidencia")
async def post_incidencia(incidencia: Incidencia):
    print("Entra por aca")
    db = get_db()
    incidencias = db["incidencias"]

    nueva_incidencia = incidencia.dict()  # Convierte el objeto Pydantic en un diccionario

    print(nueva_incidencia)

    resultado = incidencias.insert_one(nueva_incidencia)
    incidencia_insertada = incidencias.find_one({"_id": resultado.inserted_id})
    incidencia_insertada["_id"] = str(incidencia_insertada["_id"])

    return incidencia_insertada

@incidencia_router.get("/incidencias")
async def get_incidencia(active: Optional[bool] = Query(None)):
    db = get_db()

    filtro = {}
    if active is not None:
        filtro["estado"] = "Activa" if active else "Inactiva"

    incidencias_cursor = db.incidencias.find(filtro)

    incidencias = []
    for incidencia in incidencias_cursor:
        incidencia["_id"] = str(incidencia["_id"])
        incidencias.append(incidencia)

    return incidencias
