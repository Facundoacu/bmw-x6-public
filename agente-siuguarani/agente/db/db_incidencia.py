from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "db_incidencias"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

def get_db():
    return db

def guardar_incidencia_en_db(payload: dict) -> dict:
    incidencias = db["incidencias"]

    resultado = incidencias.insert_one(payload)
    incidencia_insertada = incidencias.find_one({"_id": resultado.inserted_id})
    incidencia_insertada["_id"] = str(incidencia_insertada["_id"])
    return incidencia_insertada