"""Medical Booking API - Sistema de Reservas Médicas."""

import json
from pathlib import Path
from datetime import date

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

HORARIOS = json.loads(
    (RUTA_DATOS / "horarios.json").read_text(
        encoding="utf-8"
    )
)

@app.get(
    "/medicos/{medico_id}/horarios",
    tags=["Horarios"],
)
def consultar_horarios_disponibles(
    medico_id: int,
    fecha: date,
):
    if fecha < date.today():
        raise HTTPException(
            status_code=400,
            detail="La fecha no puede ser anterior a hoy",
        )

    medico = next(
        (
            item
            for item in MEDICOS
            if item["id"] == medico_id and item["activo"]
        ),
        None,
    )

    if medico is None:
        raise HTTPException(
            status_code=404,
            detail="El médico no existe o está inactivo.",
        )

    horarios_disponibles = [
        {
            "id": horario["id"],
            "medico_id": horario["medico_id"],
            "fecha": horario["fecha"],
            "hora": horario["hora"],
        }
        for horario in HORARIOS
        if horario["medico_id"] == medico_id
        and horario["fecha"] == fecha.isoformat()
        and horario["estado"] == "Disponible"
    ]

    return sorted(
        horarios_disponibles,
        key=lambda horario: horario["hora"],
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