from fastapi.testclient import TestClient

import main

cliente = TestClient(main.app)


def test_consultar_especialidades_activas():
    respuesta = cliente.get("/especialidades")

    assert respuesta.status_code == 200
    assert respuesta.json() == [
        {"id": 1, "nombre": "Cardiología"},
        {"id": 2, "nombre": "Dermatología"},
        {"id": 3, "nombre": "Pediatría"},
        {"id": 4, "nombre": "Traumatología"},
    ]


def test_no_mostrar_especialidades_inactivas():
    respuesta = cliente.get("/especialidades")

    assert respuesta.status_code == 200
    assert all(
        especialidad["id"] != 5
        for especialidad in respuesta.json()
    )


def test_sin_especialidades_activas(monkeypatch):
    monkeypatch.setattr(
        main,
        "ESPECIALIDADES",
        [
            {
                "id": 5,
                "nombre": "Neurología",
                "activo": False,
            }
        ],
    )

    respuesta = cliente.get("/especialidades")

    assert respuesta.status_code == 200
    assert respuesta.json() == []