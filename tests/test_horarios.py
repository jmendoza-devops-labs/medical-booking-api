from datetime import date, timedelta

from fastapi.testclient import TestClient

import main

cliente = TestClient(main.app)


def test_consultar_horarios_disponibles():
    fecha = (date.today() + timedelta(days=7)).isoformat()

    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 200
    assert isinstance(respuesta.json(), list)


def test_horarios_disponibles_ordenados(monkeypatch):
    fecha = (date.today() + timedelta(days=7)).isoformat()

    monkeypatch.setattr(
        main,
        "HORARIOS",
        [
            {
                "id": 1,
                "medico_id": 1,
                "fecha": fecha,
                "hora": "10:00",
                "estado": "Disponible",
            },
            {
                "id": 2,
                "medico_id": 1,
                "fecha": fecha,
                "hora": "09:00",
                "estado": "Disponible",
            },
        ],
    )

    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 200
    assert [h["hora"] for h in respuesta.json()] == [
        "09:00",
        "10:00",
    ]


def test_excluir_horarios_reservados_y_bloqueados(monkeypatch):
    fecha = (date.today() + timedelta(days=7)).isoformat()

    monkeypatch.setattr(
        main,
        "HORARIOS",
        [
            {
                "id": 1,
                "medico_id": 1,
                "fecha": fecha,
                "hora": "09:00",
                "estado": "Disponible",
            },
            {
                "id": 2,
                "medico_id": 1,
                "fecha": fecha,
                "hora": "10:00",
                "estado": "Reservado",
            },
            {
                "id": 3,
                "medico_id": 1,
                "fecha": fecha,
                "hora": "11:00",
                "estado": "Bloqueado",
            },
        ],
    )

    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 200
    assert [h["id"] for h in respuesta.json()] == [1]


def test_filtrar_por_medico_y_fecha(monkeypatch):
    fecha = (date.today() + timedelta(days=7)).isoformat()
    otra_fecha = (date.today() + timedelta(days=8)).isoformat()

    monkeypatch.setattr(
        main,
        "HORARIOS",
        [
            {
                "id": 1,
                "medico_id": 1,
                "fecha": fecha,
                "hora": "09:00",
                "estado": "Disponible",
            },
            {
                "id": 2,
                "medico_id": 2,
                "fecha": fecha,
                "hora": "10:00",
                "estado": "Disponible",
            },
            {
                "id": 3,
                "medico_id": 1,
                "fecha": otra_fecha,
                "hora": "11:00",
                "estado": "Disponible",
            },
        ],
    )

    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 200
    assert [h["id"] for h in respuesta.json()] == [1]


def test_fecha_pasada():
    fecha = (date.today() - timedelta(days=1)).isoformat()

    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 400
    assert respuesta.json()["detail"] == (
        "La fecha no puede ser anterior a hoy"
    )


def test_medico_sin_disponibilidad(monkeypatch):
    fecha = (date.today() + timedelta(days=7)).isoformat()

    monkeypatch.setattr(main, "HORARIOS", [])

    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_medico_inexistente():
    fecha = (date.today() + timedelta(days=7)).isoformat()

    respuesta = cliente.get(
        "/medicos/999/horarios",
        params={"fecha": fecha},
    )

    assert respuesta.status_code == 404


def test_formato_fecha_invalido():
    respuesta = cliente.get(
        "/medicos/1/horarios",
        params={"fecha": "fecha-invalida"},
    )

    assert respuesta.status_code == 422