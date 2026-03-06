from fastapi import FastAPI
from .rutas import router as reportes_router

app = FastAPI(title="Microservicio de Gestión de Reportes")

# Aquí "conectamos" el archivo de rutas a la app principal
app.include_router(reportes_router)

@app.get("/")
def home():
    return {"mensaje": "Servicio de Reportes Activo v1.0"}