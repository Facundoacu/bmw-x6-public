from fastapi import APIRouter, Query
from typing import Optional
from agente.db.db_incidencia import get_db

incidencia_router = APIRouter()

@incidencia_router.post("/incidencias")
async def post_incidencia():
    db = get_db()
    incidencias = db["incidencias"]

    nueva_incidencia =      {
        "id": "3",
        "nombre": "Dificultad excesiva en los exámenes",
        "target": "Análisis Matemático II",
        "comentario": "El contenido evaluado supera lo dado en clase",
        "estado": "Inactiva"
    }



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
