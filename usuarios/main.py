from fastapi import FastAPI

app = FastAPI(title="Microservicio de Identidad (Usuarios)")

# Base de datos simulada (En memoria)
usuarios_db = [
    {"id": 1, "nombre": "Eduardo", "email": "eduardo@test.com", "rol": "admin"},
    {"id": 2, "nombre": "Invitado", "email": "guest@test.com", "rol": "user"}
]

@app.get("/")
def home():
    return {"servicio": "Usuarios", "status": "activo"}

@app.get("/usuarios/{usuario_id}")
def obtener_usuario(usuario_id: int):
    # Simulación de búsqueda
    usuario = next((u for u in usuarios_db if u["id"] == usuario_id), None)
    return usuario if usuario else {"error": "Usuario no encontrado"}