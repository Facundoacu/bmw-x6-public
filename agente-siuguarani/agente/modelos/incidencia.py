from pydantic import BaseModel
from datetime import datetime

class Incidencia(BaseModel):
    titulo: str
    descripcion: str
    fecha_creacion: datetime
