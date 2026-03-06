from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Definimos los modelos aquí si son pequeños, o en un models.py aparte
class Coordenada(BaseModel):
    latitud: float
    longitud: float

class DatosMapa(BaseModel):
    id_zona: str
    centro: Coordenada
    radio_busqueda_km: float
    capa_visual: str
    motor_renderizado: str

@router.get("/geo/zona-busqueda/{id_reporte}", response_model=DatosMapa)
async def generar_zona_busqueda(id_reporte: str):
    """Simulación de cálculo geoespacial."""
    return {
        "id_zona": f"ZONA-{id_reporte[0:4]}",
        "centro": {"latitud": 19.4124, "longitud": -98.1404},
        "radio_busqueda_km": 5.0,
        "capa_visual": "SATELLITE",
        "motor_renderizado": "Azure Maps API v2.1"
    }