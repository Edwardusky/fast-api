from pydantic import BaseModel
from datetime import datetime

class Persona(BaseModel):
    nombre_completo: str
    edad: int
    descripcion_fisica: str
    foto_url: str

class Reporte(BaseModel):
    id_reporte: str
    folio_interno: str
    fecha_desaparicion: datetime
    estatus: str
    persona: Persona
    nivel_riesgo: str