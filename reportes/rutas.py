from fastapi import APIRouter, HTTPException
from .models import Reporte  

router = APIRouter()

# Base de datos simulada 
base_datos_reportes = [
    {
        "id_reporte": "123e4567-e89b-12d3-a456-426614174000",
        "folio_interno": "TLAX-2026-001",
        "fecha_desaparicion": "2026-02-28T14:30:00",
        "estatus": "ACTIVO",
        "nivel_riesgo": "ALTO",
        "persona": {
            "nombre_completo": "Juan Pérez",
            "edad": 25,
            "descripcion_fisica": "Tez morena, 1.70m, tatuaje en brazo derecho",
            "foto_url": "https://storage.azure.com/evidencias/juan.jpg"
        }
    }
]

@router.get("/reportes/{folio}", response_model=Reporte)
async def obtener_reporte(folio: str):
    """Busca expediente por folio."""
    for reporte in base_datos_reportes:
        if reporte["folio_interno"] == folio:
            return reporte
    raise HTTPException(status_code=404, detail="Expediente no encontrado")