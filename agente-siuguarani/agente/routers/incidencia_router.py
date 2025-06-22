from fastapi import APIRouter, Query, HTTPException
from fastapi.responses import JSONResponse
from typing import Optional
from agente.db.db_incidencia import get_db
from pydantic import BaseModel
from bson import ObjectId
from datetime import datetime

incidencia_router = APIRouter()

class Grafico(BaseModel):
    tipo: str
    datos: list[float]
    labels: list[str]
    name: str

class Log(BaseModel):
    fecha: str  # ISO 8601 string o datetime
    texto: str

class Incidencia(BaseModel):
    id: str
    nombre: str
    target: str
    comentario: str
    estado: str
    analisis: str
    graficos: Optional[list[Grafico]] = None
    logs: Optional[list[Log]] = None

@incidencia_router.get("/incidencia/{incidencia_id}", response_model=Incidencia)
async def get_incidencia_por_id(incidencia_id: str):
    db = get_db()
    incidencias = db["incidencias"]

    try:
        incidencia = incidencias.find_one({"_id": ObjectId(incidencia_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="ID de incidencia inválido")

    if not incidencia:
        raise HTTPException(status_code=404, detail="Incidencia no encontrada")

    incidencia["id"] = str(incidencia["_id"])
    del incidencia["_id"]

    return JSONResponse(content=incidencia)

@incidencia_router.post("/incidencia/crear-incidencia")
async def post_incidencia(incidencia: Incidencia):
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

def agregar_grafico_a_incidencia(incidencia_id: str, grafico: Grafico):
    db = get_db()
    incidencias = db["incidencias"]
    # Buscar la incidencia por id
    incidencia = incidencias.find_one({"_id": ObjectId(incidencia_id)})
    if not incidencia:
        return {"error": "Incidencia no encontrada"}
    # Agregar el gráfico a la lista de gráficos
    graficos = incidencia.get("graficos", [])
    graficos.append(grafico.model_dump())
    incidencias.update_one({"_id": ObjectId(incidencia_id)}, {"$set": {"graficos": graficos}})
    # Devolver la incidencia actualizada
    incidencia_actualizada = incidencias.find_one({"_id": ObjectId(incidencia_id)})
    incidencia_actualizada["_id"] = str(incidencia_actualizada["_id"])
    return incidencia_actualizada

def agregar_log_a_incidencia(incidencia_id: str, log: Log):
    db = get_db()
    incidencias = db["incidencias"]
    incidencia = incidencias.find_one({"_id": ObjectId(incidencia_id)})
    if not incidencia:
        return {"error": "Incidencia no encontrada"}
    logs = incidencia.get("logs", [])
    logs.append(log.model_dump())
    incidencias.update_one({"_id": ObjectId(incidencia_id)}, {"$set": {"logs": logs}})
    incidencia_actualizada = incidencias.find_one({"_id": ObjectId(incidencia_id)})
    incidencia_actualizada["_id"] = str(incidencia_actualizada["_id"])
    return incidencia_actualizada

"""def agregar_log_por_chat_id(chat_id: str, texto: str):
    db = get_db()
    coleccion = db["incidencias"]
    log_entry = {
        "fecha": datetime.now().isoformat(),
        "texto": texto
    }
    coleccion.update_one(
        {"_id": ObjectId(chat_id)},
        {"$push": {"logs": log_entry}}
    )
    return {"message": "Log agregado a todas las incidencias encontradas"}
"""
def actualizar_analisis_incidencia(incidencia_id: str, analisis: str):
    db = get_db()
    incidencias = db["incidencias"]
    incidencia = incidencias.find_one({"_id": ObjectId(incidencia_id)})
    if not incidencia:
        return {"error": "Incidencia no encontrada"}
    incidencias.update_one({"_id": ObjectId(incidencia_id)}, {"$set": {"analisis": analisis}})
    incidencia_actualizada = incidencias.find_one({"_id": ObjectId(incidencia_id)})
    incidencia_actualizada["_id"] = str(incidencia_actualizada["_id"])
    return incidencia_actualizada
