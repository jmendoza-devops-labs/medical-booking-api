"""Medical Booking API - Sistema de Reservas Médicas."""

from fastapi import FastAPI

app = FastAPI(
    title="Medical Booking API",
    description="API REST para la gestión de reservas médicas.",
    version="1.0.0",
)


@app.get("/health", tags=["Health"])
def health():
    return {"estado": "ok"}