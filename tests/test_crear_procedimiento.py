from src.infrastructure.orm_models import PacienteORM
from src.infrastructure.database import db
from datetime import date


def test_crear_procedimiento_exitoso(client):
    """
    CU03: Flujo principal — el urólogo crea un procedimiento para un paciente sin procedimiento activo.
    """
    paciente = PacienteORM(
        dni="55555555B",
        nombre="Carlos",
        apellidos="Martínez",
        fecha_nacimiento=date(1975, 3, 10),
        direccion="Calle Nueva 5",
        telefono="612345678"
    )
    db.session.add(paciente)
    db.session.commit()

    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post('/api/procedimientos', json={"id_paciente": paciente.id_paciente}, headers=headers)

    data = response.get_json()

    assert response.status_code == 201
    assert "id_procedimiento" in data
    assert "Procedimiento clínico creado" in data["mensaje"]


def test_crear_procedimiento_ya_activo(client, procedimiento_activo):
    """
    CU03: Flujo alternativo — el paciente ya tiene un procedimiento activo, se devuelve 409.
    """
    from src.infrastructure.orm_models import ProcedimientoClinicoORM
    orm_proc = db.session.get(ProcedimientoClinicoORM, procedimiento_activo)
    paciente_id = orm_proc.paciente_id

    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post('/api/procedimientos', json={"id_paciente": paciente_id}, headers=headers)

    data = response.get_json()

    assert response.status_code == 409
    assert "ya tiene un procedimiento activo" in data["error"]
