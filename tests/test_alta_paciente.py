from src.domain.models import ProcedimientoClinico


def test_set_finished_procedimiento_activo():
    """
    Prueba que finalizar un procedimiento activo cambia su estado correctamente.
    """
    procedimiento = ProcedimientoClinico(
        paciente_id=1,
        urologo_id=1
    )

    ok, error = procedimiento.set_finished()

    assert ok is True
    assert error is None
    assert procedimiento.estado == "finalizado"


def test_set_finished_procedimiento_ya_finalizado():
    """
    Prueba que finalizar un procedimiento ya finalizado devuelve un error.
    """
    procedimiento = ProcedimientoClinico(
        paciente_id=1,
        urologo_id=1,
        estado="finalizado"
    )

    ok, error = procedimiento.set_finished()

    assert ok is False
    assert error is not None
    assert "ya está finalizado" in error
    assert procedimiento.estado == "finalizado"


def test_dar_de_alta_exitoso(client, procedimiento_activo):
    """
    Prueba el CU07 completo: el urólogo da de alta al paciente correctamente.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.patch(f'/api/procedimientos/{procedimiento_activo}/alta', headers=headers)

    data = response.get_json()

    assert response.status_code == 200
    assert "éxito" in data["message"]


def test_dar_de_alta_sin_token(client, procedimiento_activo):
    """
    Prueba que sin token la API bloquea el alta con 401 Unauthorized.
    """
    response = client.patch(f'/api/procedimientos/{procedimiento_activo}/alta')

    data = response.get_json()

    assert response.status_code == 401
    assert "Falta el token" in data["error"]


def test_dar_de_alta_procedimiento_inexistente(client):
    """
    Prueba que intentar dar de alta un procedimiento que no existe devuelve 404.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.patch('/api/procedimientos/9999/alta', headers=headers)

    data = response.get_json()

    assert response.status_code == 404
    assert "no existe" in data["error"]


def test_dar_de_alta_procedimiento_ya_finalizado(client, procedimiento_activo):
    """
    Prueba que intentar dar de alta un procedimiento ya finalizado devuelve 400.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    client.patch(f'/api/procedimientos/{procedimiento_activo}/alta', headers=headers)
    response = client.patch(f'/api/procedimientos/{procedimiento_activo}/alta', headers=headers)

    data = response.get_json()

    assert response.status_code == 400
    assert "ya está finalizado" in data["error"]
