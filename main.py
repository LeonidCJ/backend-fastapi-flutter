# main.py

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os
import uvicorn
from pathlib import Path

app = FastAPI()

# Modelo para el login
class LoginRequest(BaseModel):
    email: str
    password: str

# Habilitar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_PATH = Path(__file__).resolve().parent

@app.get("/")
async def read_root():
    return {"status": "ok", "message": "Backend FastAPI en ejecución"}

@app.get("/usuarios")
async def get_usuarios():
    # Se corrige el nombre del archivo a 'usuario.json'
    with open(BASE_PATH / "usuario.json", encoding="utf-8") as f:
        return json.load(f)

@app.post("/login")
async def login(data: LoginRequest):
    # Validación de usuario y autenticación
    with open(BASE_PATH / "usuario.json", encoding="utf-8") as f:
        usuarios = json.load(f)
    
    for user in usuarios:
        if user["email"] == data.email and user["password"] == data.password:
            return {"success": True, "message": "Login exitoso", "user": user["email"]}
    
    raise HTTPException(status_code=401, detail="Email o contraseña incorrectos")

@app.get("/personas")
async def get_personas():
    # Se corrige el nombre del archivo a 'persona.json'
    with open(BASE_PATH / "persona.json", encoding="utf-8") as f:
        return json.load(f)

if __name__ == "__main__":
    # Render usa la variable de entorno PORT para asignar el puerto dinámicamente
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)