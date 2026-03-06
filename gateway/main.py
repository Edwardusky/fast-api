from fastapi import FastAPI
from .rutas import router as gateway_router

app = FastAPI(title="API Gateway - Sistema Búsqueda")

app.include_router(gateway_router)