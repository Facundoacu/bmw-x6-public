
from pymongo import MongoClient
from datetime import datetime
from langchain.memory import ConversationBufferMemory
from langchain.memory.chat_message_histories import ChatMessageHistory
from langchain.schema import BaseMessage

# Conexión a MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client.chatguarani
coleccion = db.conversaciones 
def inicializar_sesion(chat_id: str):
    existente = coleccion.find_one({"chat_id": chat_id})

    if existente:
        historial = ChatMessageHistory()
        for mensaje in existente.get("historial", []):
            if mensaje["rol"] == "usuario":
                historial.add_user_message(mensaje["mensaje"])
            elif mensaje["rol"] == "agente":
                historial.add_ai_message(mensaje["mensaje"])

        memoria = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            chat_memory=historial
        )

        estado = existente.get("estado", "refinamiento")
        consulta_refinada = existente.get("consulta_refinada", None)
        return memoria, estado, consulta_refinada
    else:
        memoria = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        coleccion.insert_one({
            "chat_id": chat_id,
            "estado": "refinamiento",
            "consulta_refinada": None,
            "historial": []
        })
        return memoria, "refinamiento", None

def guardar_estado(chat_id: str, estado: str, consulta_refinada: str | None = None):
    update = {
        "estado": estado,
        "fecha_actualizacion": datetime.utcnow()
    }

    if consulta_refinada is not None:
        # Consultamos si ya hay una consulta_refinada guardada
        doc = coleccion.find_one({"chat_id": chat_id}, {"consulta_refinada": 1})
        if not doc or doc.get("consulta_refinada") is None:
            update["consulta_refinada"] = consulta_refinada
        else:
            # Ya existe una refinada previa → NO la tocamos
            print(f"[INFO] Ya existe consulta_refinada, no se sobreescribe para chat_id={chat_id}")
    else:
        # No se guarda consulta_refinada si es None (no la tocamos)
        pass

    coleccion.update_one(
        {"chat_id": chat_id},
        {"$set": update},
        upsert=True
    )
def agregar_log_chat(chat_id: str, texto: str):
    """
    Agrega un log (evento) al historial del chat para fines de trazabilidad.
    Se agrega como mensaje del rol "log" para distinguirlo del usuario y del agente.
    """
    coleccion.update_one(
        {"chat_id": chat_id},
        {"$push": {
            "historial": {
                "rol": "log",
                "mensaje": texto,
                "timestamp": datetime.utcnow()
            }
        }},
        upsert=True
    )

def agregar_mensaje(chat_id: str, rol: str, mensaje: str):
    coleccion.update_one(
        {"chat_id": chat_id},
        {"$push": {
            "historial": {
                "rol": rol,
                "mensaje": mensaje,
                "timestamp": datetime.utcnow()
            }
        }},
        upsert=True
    )

def limpiar_conversacion(chat_id: str):
    coleccion.delete_one({"chat_id": chat_id})

def obtener_consulta_refinada(chat_id: str) -> str | None:
    documento = coleccion.find_one({"chat_id": chat_id})
    return documento.get("consulta_refinada") if documento else None