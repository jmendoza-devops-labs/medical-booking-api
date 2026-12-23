"""Medical Booking API - Sistema de Reservas Médicas."""

import json
from pathlib import Path

from fastapi import FastAPI, HTTPException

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

MEDICOS = json.loads(
    (RUTA_DATOS / "medicos.json").read_text(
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


@app.get(
    "/especialidades/{especialidad_id}/medicos",
    tags=["Médicos"],
)
def consultar_medicos_por_especialidad(especialidad_id: int):

    especialidad = next(
        (
            item
            for item in ESPECIALIDADES
            if item["id"] == especialidad_id and item["activo"]
        ),
        None,
    )

    if especialidad is None:
        raise HTTPException(
            status_code=404,
            detail="La especialidad no existe o está inactiva.",
        )

    return [
        {
            "id": medico["id"],
            "nombre": medico["nombre"],
            "especialidad": especialidad["nombre"],
        }
        for medico in MEDICOS
        if medico["especialidad_id"] == especialidad_id
        and medico["activo"]
    ]