from fastapi import FastAPI, HTTPException
import httpx # Cliente HTTP para comunicarse entre microservicios

app = FastAPI(title="API Gateway - Sistema de Búsqueda")

# Direcciones de los otros  microservicios
# 8001 para Usuarios y 8002 Reportes
URL_USUARIOS = "http://127.0.0.1:8001"
URL_REPORTES = "http://127.0.0.1:8002"

@app.get("/")
def home():
    return {"mensaje": "Gateway Activo. Ve a /docs para probar."}

@app.get("/expediente-completo/{usuario_id}")
async def obtener_expediente_completo(usuario_id: int):
    async with httpx.AsyncClient() as client:
        try:
            # 1. INVOCACIÓN A MICROSERVICIO USUARIOS (Puerto 8001)
            # Solicitamos los datos personales del usuario
            respuesta_usuario = await client.get(f"{URL_USUARIOS}/usuarios/{usuario_id}")
            if respuesta_usuario.status_code != 200:
                raise HTTPException(status_code=404, detail="Usuario no encontrado en MS Usuarios")
            datos_usuario = respuesta_usuario.json()

            # 2. INVOCACIÓN A MICROSERVICIO REPORTES (Puerto 8002)
            # Solicitamos los reportes creados por ese usuario
            respuesta_reportes = await client.get(f"{URL_REPORTES}/reportes/usuario/{usuario_id}")
            datos_reportes = respuesta_reportes.json()

        except httpx.RequestError:
            # Captura errores si un microservicio está apagado
            raise HTTPException(status_code=503, detail="Error de conexión con microservicios internos")

    # 3. CONSOLIDACIÓN (Agregación de Datos)
    # Devolvemos un solo JSON combinado
    return {
        "identidad_usuario": datos_usuario,
        "historial_actividad": datos_reportes,
        "origen_datos": "Integrado por API Gateway (FastAPI)"
    }