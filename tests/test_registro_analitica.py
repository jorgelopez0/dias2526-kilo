from datetime import date
from src.domain.models import Analitica

DATOS_VALIDOS = {
    "fecha_realizacion": "2025-05-15",
    "psa": 4.5,
    "leucocitos": 7000,
    "hemoglobina": 14.2,
    "hematocrito": 42.5,
    "plaquetas": 250000,
    "creatinina": 0.9,
    "glucosa": 95.0,
    "colesterol": 185.0,
    "observaciones": "Sin anomalías"
}


def test_registrar_resultados_exitoso():
    """
    Prueba que registrar resultados válidos en una analítica pendiente la marca como completada.
    """
    analitica = Analitica(procedimiento_id=1)

    ok, campos_invalidos = analitica.registrar_resultados(
        analista_id=1,
        fecha_realizacion=date(2025, 5, 15),
        psa=4.5,
        leucocitos=7000,
        hemoglobina=14.2,
        hematocrito=42.5,
        plaquetas=250000,
        creatinina=0.9,
        glucosa=95.0,
        colesterol=185.0,
        observaciones="Sin anomalías"
    )

    assert ok is True
    assert campos_invalidos is None
    assert analitica.estado == "completada"
    assert analitica.psa == 4.5


def test_registrar_resultados_analitica_ya_completada():
    """
    Prueba que intentar registrar resultados en una analítica ya completada devuelve error.
    """
    analitica = Analitica(procedimiento_id=1, estado="completada")

    ok, campos_invalidos = analitica.registrar_resultados(
        analista_id=1,
        fecha_realizacion=date(2025, 5, 15),
        psa=4.5,
        leucocitos=7000,
        hemoglobina=14.2,
        hematocrito=42.5,
        plaquetas=250000,
        creatinina=0.9,
        glucosa=95.0,
        colesterol=185.0,
        observaciones=""
    )

    assert ok is False
    assert campos_invalidos is not None


def test_registrar_resultados_valores_negativos():
    """
    Prueba que valores negativos en los campos numéricos son rechazados.
    """
    analitica = Analitica(procedimiento_id=1)

    ok, campos_invalidos = analitica.registrar_resultados(
        analista_id=1,
        fecha_realizacion=date(2025, 5, 15),
        psa=-1.0,
        leucocitos=-500,
        hemoglobina=14.2,
        hematocrito=42.5,
        plaquetas=250000,
        creatinina=0.9,
        glucosa=95.0,
        colesterol=185.0,
        observaciones=""
    )

    assert ok is False
    assert "psa" in campos_invalidos
    assert "leucocitos" in campos_invalidos


def test_listar_analiticas_pendientes_exitoso(client, analista_activo, analitica_pendiente):
    """
    Prueba que el analista clínico puede ver la lista de analíticas pendientes.
    """
    headers = {"Authorization": f"Bearer {analista_activo}"}

    response = client.get('/api/analiticas/pendientes', headers=headers)

    data = response.get_json()

    assert response.status_code == 200
    assert "analiticas" in data
    assert len(data["analiticas"]) == 1
    assert data["analiticas"][0]["id_analitica"] == analitica_pendiente
    assert data["analiticas"][0]["estado"] == "pendiente"


def test_listar_analiticas_pendientes_sin_token(client):
    """
    Prueba que sin token no se puede acceder a las analíticas pendientes.
    """
    response = client.get('/api/analiticas/pendientes')

    data = response.get_json()

    assert response.status_code == 401
    assert "Falta el token" in data["error"]


def test_listar_analiticas_pendientes_como_urologo(client, analitica_pendiente):
    """
    Prueba que un urólogo no puede ver las analíticas pendientes (403 Forbidden).
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get('/api/analiticas/pendientes', headers=headers)

    data = response.get_json()

    assert response.status_code == 403
    assert "Acceso denegado" in data["error"]


def test_registrar_resultados_analitica_exitoso(client, analista_activo, analitica_pendiente):
    """
    Prueba el CU05 completo: el analista registra los resultados de una analítica pendiente.
    """
    headers = {"Authorization": f"Bearer {analista_activo}"}

    response = client.post(f'/api/analiticas/{analitica_pendiente}/resultados',
                           json=DATOS_VALIDOS, headers=headers)

    data = response.get_json()

    assert response.status_code == 200
    assert "éxito" in data["message"]


def test_registrar_resultados_sin_token(client, analitica_pendiente):
    """
    Prueba que sin token no se pueden registrar resultados.
    """
    response = client.post(f'/api/analiticas/{analitica_pendiente}/resultados',
                           json=DATOS_VALIDOS)

    data = response.get_json()

    assert response.status_code == 401
    assert "Falta el token" in data["error"]


def test_registrar_resultados_analitica_inexistente(client, analista_activo):
    """
    Prueba que registrar resultados en una analítica que no existe devuelve 404.
    """
    headers = {"Authorization": f"Bearer {analista_activo}"}

    response = client.post('/api/analiticas/9999/resultados',
                           json=DATOS_VALIDOS, headers=headers)

    data = response.get_json()

    assert response.status_code == 404
    assert "no existe" in data["error"]


def test_registrar_resultados_como_urologo(client, analitica_pendiente):
    """
    Prueba que un urólogo no puede registrar resultados de analítica (403 Forbidden).
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(f'/api/analiticas/{analitica_pendiente}/resultados',
                           json=DATOS_VALIDOS, headers=headers)

    data = response.get_json()

    assert response.status_code == 403
    assert "Acceso denegado" in data["error"]
