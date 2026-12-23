from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_consultar_medicos_por_especialidad():
    respuesta = cliente.get("/especialidades/1/medicos")

    assert respuesta.status_code == 200
    assert respuesta.json() == [
        {
            "id": 1,
            "nombre": "Carlos Mendoza",
            "especialidad": "Cardiología",
        },
        {
            "id": 2,
            "nombre": "Andrea Torres",
            "especialidad": "Cardiología",
        },
    ]


def test_excluir_medicos_inactivos():
    respuesta = cliente.get("/especialidades/1/medicos")

    assert respuesta.status_code == 200
    assert all(
        medico["id"] != 5
        for medico in respuesta.json()
    )


def test_especialidad_sin_medicos():
    respuesta = cliente.get("/especialidades/4/medicos")

    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_especialidad_inexistente():
    respuesta = cliente.get("/especialidades/999/medicos")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == (
        "La especialidad no existe o está inactiva."
    )


def test_especialidad_inactiva():
    respuesta = cliente.get("/especialidades/5/medicos")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == (
        "La especialidad no existe o está inactiva."
    )


def test_identificador_invalido():
    respuesta = cliente.get("/especialidades/abc/medicos")

    assert respuesta.status_code == 422