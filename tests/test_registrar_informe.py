DATOS_INFORME = {
    "antecedentes": "Hipertensión arterial",
    "sintomas": "Micción frecuente nocturna",
    "exploracion": "Próstata aumentada de tamaño"
}


def test_registrar_informe_exitoso(client, procedimiento_activo):
    """
    CU04: Flujo principal — el urólogo registra el informe y el sistema crea la analítica pendiente.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(f'/api/procedimientos/{procedimiento_activo}/informe',
                           json=DATOS_INFORME, headers=headers)

    data = response.get_json()

    assert response.status_code == 201
    assert "Informe registrado" in data["mensaje"]
    assert "analítica solicitada" in data["mensaje"]


def test_registrar_informe_sin_token(client, procedimiento_activo):
    """
    CU04: Sin token devuelve 401 Unauthorized.
    """
    response = client.post(f'/api/procedimientos/{procedimiento_activo}/informe',
                           json=DATOS_INFORME)

    data = response.get_json()

    assert response.status_code == 401
    assert "Falta el token" in data["error"]


def test_registrar_informe_faltan_datos(client, procedimiento_activo):
    """
    CU04: Faltan campos obligatorios devuelve 400 Bad Request.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(f'/api/procedimientos/{procedimiento_activo}/informe',
                           json={"antecedentes": "Solo antecedentes"}, headers=headers)

    data = response.get_json()

    assert response.status_code == 400
    assert "Faltan datos obligatorios" in data["error"]


def test_registrar_informe_duplicado(client, procedimiento_activo):
    """
    CU04: Registrar un segundo informe en el mismo procedimiento devuelve 409.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    client.post(f'/api/procedimientos/{procedimiento_activo}/informe',
                json=DATOS_INFORME, headers=headers)

    response = client.post(f'/api/procedimientos/{procedimiento_activo}/informe',
                           json=DATOS_INFORME, headers=headers)

    data = response.get_json()

    assert response.status_code == 409
    assert "ya tiene un informe" in data["error"]
