# main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
import os
import uvicorn
from pathlib import Path

app = FastAPI()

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

@app.get("/personas")
async def get_personas():
    # Se corrige el nombre del archivo a 'persona.json'
    with open(BASE_PATH / "persona.json", encoding="utf-8") as f:
        return json.load(f)

if __name__ == "__main__":
    # Render usa la variable de entorno PORT para asignar el puerto dinámicamente
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)