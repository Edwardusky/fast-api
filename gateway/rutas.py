from fastapi import APIRouter, HTTPException
import httpx
from pydantic import BaseModel

router = APIRouter()

# URLs de los otros servicios
URL_REPORTES = "http://127.0.0.1:8001"
URL_GEO = "http://127.0.0.1:8002"

class RespuestaUnificada(BaseModel):
    mensaje: str
    datos_expediente: dict
    configuracion_mapa: dict
    origen: str

@router.get("/expediente-completo/{folio}", response_model=RespuestaUnificada)
async def obtener_vista_completa(folio: str):
    async with httpx.AsyncClient() as client:
        # 1. Llamada a Reportes
        try:
            resp_reporte = await client.get(f"{URL_REPORTES}/reportes/{folio}")
            resp_reporte.raise_for_status()
            datos_reporte = resp_reporte.json()
        except httpx.HTTPStatusError:
            raise HTTPException(status_code=404, detail="Reporte no encontrado")

        # 2. Llamada a Geo
        id_interno = datos_reporte["id_reporte"]
        resp_geo = await client.get(f"{URL_GEO}/geo/zona-busqueda/{id_interno}")
        datos_mapa = resp_geo.json()

    return {
        "mensaje": "Expediente cargado exitosamente",
        "datos_expediente": datos_reporte,
        "configuracion_mapa": datos_mapa,
        "origen": "API Gateway Modular"
    }