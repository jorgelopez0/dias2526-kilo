
def test_registrar_informe_exito(client):
    """CU04: Flujo Principal - Registra informe y genera analítica automática"""
    # 1. Primero necesitamos que exista un procedimiento activo (ID 1)
    client.post('/procedimientos', json={"id_paciente": 1, "urologo_id": 1})

    payload_informe = {
        "antecedentes": "Hipertensión",
        "sintomas": "Micción frecuente",
        "exploracion": "Próstata agrandada"
    }

    # Hacemos la petición al endpoint de tu CU04
    # (Añade headers={"Authorization": f"Bearer {token}"} si usáis JWT aquí)
    response = client.post('/procedimientos/1/informe', json=payload_informe)
    
    assert response.status_code == 201
    datos = response.get_json()
    assert "Informe registrado y analítica solicitada" in datos["mensaje"]

def test_registrar_informe_faltan_datos(client):
    """CU04: Flujo Alternativo - Faltan campos obligatorios (400 Bad Request)"""
    client.post('/procedimientos', json={"id_paciente": 1, "urologo_id": 1})

    # Falta 'exploracion'
    payload_incompleto = {
        "antecedentes": "Hipertensión",
        "sintomas": "Micción frecuente"
    }

    response = client.post('/procedimientos/1/informe', json=payload_incompleto)
    assert response.status_code == 400
    assert "Faltan datos obligatorios" in response.get_json()["error"]