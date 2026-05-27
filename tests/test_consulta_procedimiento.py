def test_consultar_procedimiento_exitoso(client, procedimiento_activo):
    """
    Prueba el CU06 completo: el urólogo consulta un procedimiento y recibe sus datos.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get(f'/api/procedimientos/{procedimiento_activo}', headers=headers)

    data = response.get_json()

    assert response.status_code == 200
    assert data["id_procedimiento"] == procedimiento_activo
    assert data["estado"] == "activo"


def test_consultar_procedimiento_sin_token(client, procedimiento_activo):
    """
    Prueba que sin token la API bloquea la consulta con 401 Unauthorized.
    """
    response = client.get(f'/api/procedimientos/{procedimiento_activo}')

    data = response.get_json()

    assert response.status_code == 401
    assert "Falta el token" in data["error"]


def test_consultar_procedimiento_inexistente(client):
    """
    Prueba que consultar un procedimiento que no existe devuelve 404.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get('/api/procedimientos/9999', headers=headers)

    data = response.get_json()

    assert response.status_code == 404
    assert "no existe" in data["error"]


def test_listar_procedimientos_paciente_exitoso(client, procedimiento_activo):
    """
    Prueba que el urólogo puede listar todos los procedimientos de un paciente.
    """
    from src.infrastructure.orm_models import ProcedimientoClinicoORM
    from src.infrastructure.database import db

    orm_proc = db.session.get(ProcedimientoClinicoORM, procedimiento_activo)
    paciente_id = orm_proc.paciente_id

    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get(f'/api/pacientes/{paciente_id}/procedimientos', headers=headers)

    data = response.get_json()

    assert response.status_code == 200
    assert "procedimientos" in data
    assert len(data["procedimientos"]) == 1
    assert data["procedimientos"][0]["estado"] == "activo"


def test_listar_procedimientos_paciente_sin_token(client, procedimiento_activo):
    """
    Prueba que sin token no se puede listar procedimientos de un paciente.
    """
    response = client.get('/api/pacientes/1/procedimientos')

    data = response.get_json()

    assert response.status_code == 401
    assert "Falta el token" in data["error"]
