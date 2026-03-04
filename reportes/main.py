from fastapi import FastAPI

app = FastAPI(title="Microservicio de Expedientes (Reportes)")

# Base de datos simulada
reportes_db = [
    {"id": 100, "titulo": "Desaparición en Apizaco", "usuario_id": 1, "estado": "ACTIVO"},
    {"id": 101, "titulo": "Avistamiento Zona Centro", "usuario_id": 2, "estado": "VERIFICANDO"}
]

@app.get("/")
def home():
    return {"servicio": "Reportes", "status": "activo"}

@app.get("/reportes")
def listar_reportes():
    return reportes_db

@app.get("/reportes/usuario/{usuario_id}")
def reportes_por_usuario(usuario_id: int):
    # Filtra reportes creados por un usuario específico
    return [r for r in reportes_db if r["usuario_id"] == usuario_id]