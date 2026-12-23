"""Medical Booking API - Sistema de Reservas Médicas."""

import json
from pathlib import Path

from fastapi import FastAPI

app = FastAPI(
    title="Medical Booking API",
    description="API REST para la gestión de reservas médicas.",
    version="1.0.0",
)

RUTA_DATOS = Path(__file__).parent / "datos"

ESPECIALIDADES = json.loads(
    (RUTA_DATOS / "especialidades.json").read_text(
        encoding="utf-8"
    )
)


@app.get("/health", tags=["Health"])
def health():
    return {"estado": "ok"}


@app.get("/especialidades", tags=["Especialidades"])
def consultar_especialidades():
    return [
        {
            "id": especialidad["id"],
            "nombre": especialidad["nombre"],
        }
        for especialidad in ESPECIALIDADES
        if especialidad["activo"]
    ]