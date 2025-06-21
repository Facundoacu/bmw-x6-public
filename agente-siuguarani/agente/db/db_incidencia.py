from pymongo import MongoClient
from datetime import datetime

MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "db_incidencias"

client = MongoClient(MONGO_URI)
db = client["db_incidencias"]
coleccion = db["incidencias"]
incidencia = {
    "nombre": "Problema con consulta a API Guaraní",
    "target": "API Guaraní",
    "comentario": "Falla al obtener historia académica",
    "estado": "pendiente",
    "analisis": "Aún no analizada",
    "graficos": [],
    "logs": [
        {
            "fecha": datetime.now().isoformat(),
            "texto": "Incidencia creada para seguimiento de problema"
        }
    ]
}

resultado = coleccion.insert_one(incidencia)
def get_db():
    return db

def guardar_incidencia_en_db(payload: dict) -> dict:
    incidencias = db["incidencias"]

    resultado = incidencias.insert_one(payload)
    incidencia_insertada = incidencias.find_one({"_id": resultado.inserted_id})
    if incidencia_insertada is not None:
        incidencia_insertada["_id"] = str(incidencia_insertada["_id"])
        return incidencia_insertada
    else:
        return {}
    
def obtener_incidencia_id_por_chat(chat_id: str) -> str | None:
    doc = coleccion.find_one({"chat_id": chat_id})
    return doc.get("incidencia_id") if doc else None