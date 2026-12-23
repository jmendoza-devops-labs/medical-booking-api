from datetime import date, timedelta

from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_consultar_horarios_disponibles():
    fecha = (date.today() + timedelta(days=7)).isoformat()

    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 200
    assert isinstance(respuesta.json(), list)