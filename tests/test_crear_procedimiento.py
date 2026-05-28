
def test_crear_procedimiento_exito(client):
    """CU03: Flujo Principal - Creación correcta de procedimiento"""
    # Asumimos que la BD de prueba (en memoria) ya tiene un paciente insertado con ID 1
    payload = {
        "id_paciente": 1,
        "urologo_id": 1
    }
    
    # Haz la petición POST (añade el header de Authorization si el endpoint está protegido con @requiere_token)
    response = client.post('/procedimientos', json=payload)
    
    assert response.status_code == 201
    datos = response.get_json()
    assert "Procedimiento clínico creado" in datos["mensaje"]
    assert "id_procedimiento" in datos

def test_crear_procedimiento_ya_activo(client):
    """CU03: Flujo Alternativo - El paciente ya tiene un procedimiento activo"""
    payload = {"id_paciente": 1, "urologo_id": 1}
    
    # Primera petición: se crea bien
    client.post('/procedimientos', json=payload)
    
    # Segunda petición: debe fallar con 409 Conflict
    response = client.post('/procedimientos', json=payload)
    
    assert response.status_code == 409
    datos = response.get_json()
    assert "ya tiene un procedimiento activo" in datos["error"]