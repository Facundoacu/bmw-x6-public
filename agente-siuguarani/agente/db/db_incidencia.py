from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "db_incidencias"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

def get_db():
    return db