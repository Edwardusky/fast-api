from fastapi import FastAPI
from .rutas import router as geo_router

app = FastAPI(title="Microservicio de Visualización Geoespacial")

app.include_router(geo_router)