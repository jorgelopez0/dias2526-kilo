def test_login_exitoso(client):
    """
    Prueba que enviando credenciales correctas, la API devuelve 200 OK y un Token.
    Fíjate que le pasamos 'client' como parámetro; Pytest inyectará aquí 
    automáticamente el robot que creamos en conftest.py.
    """
    
    response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    
    data = response.get_json()
    
    assert response.status_code == 200
    assert "Login exitoso" in data["message"]
    assert "token" in data

def test_login_credenciales_invalidas(client):
    """
    Prueba que enviando una contraseña incorrecta, la API bloquea el acceso con un 401.
    """
    response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "password_incorrecta"
    })
    
    data = response.get_json()
    
    assert response.status_code == 401
    assert "Usuario o contraseña incorrectos" in data["error"]
    assert "token" not in data

def test_registrar_paciente_exitoso(client):
    """
    Prueba el CU02 completo: Hace login, obtiene el token y registra un paciente.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 201
    assert "éxito" in data["message"]
    assert data["campos_invalidos"] == []

def test_registrar_paciente_sin_token(client):
    """
    Prueba que si un intruso intenta registrar un paciente sin token, 
    el sistema lo bloquea automáticamente (401 Unauthorized).
    """
    response = client.post('/api/pacientes', json={
        "nombre": "Intruso",
        "apellidos": "Anónimo",
        "dni": "00000000A",
        "fecha_nacimiento": "1990-01-01",
        "direccion": "Desconocida",
        "telefono": "666777888"
    })
    
    data = response.get_json()
    
    assert response.status_code == 401
    assert "Falta el token" in data["error"]

def test_registrar_paciente_nombre_vacio(client):
    """
    Prueba que si el especialista autenticado intenta registrar un paciente pero el nombre está vacío,
    el sistema devuelve un error 400 con los campos inválidos.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 400
    assert "Campos inválidos" in data["error"]
    assert "nombre" in data["campos_invalidos"]

def test_registrar_paciente_apellidos_vacio(client):
    """
    Prueba que si el especialista autenticado intenta registrar un paciente pero los apellidos están vacíos,
    el sistema devuelve un error 400 con los campos inválidos.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 400
    assert "Campos inválidos" in data["error"]
    assert "apellidos" in data["campos_invalidos"]

def test_registrar_paciente_direccion_vacia(client):
    """
    Prueba que si el especialista autenticado intenta registrar un paciente pero la dirección está vacía,
    el sistema devuelve un error 400 con los campos inválidos.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 400
    assert "Campos inválidos" in data["error"]
    assert "direccion" in data["campos_invalidos"]    

def test_registrar_paciente_formato_fecha_invalida(client):
    """
    Prueba que si la fecha no tiene formato YYYY-MM-DD, la API lo rechaza.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "20-10-1985", 
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()
    assert response.status_code == 400
    assert "Formato de fecha inválido" in data["error"]

def test_registrar_paciente_fecha_posterior_invalida(client):
    """
    Prueba que si la fecha es posterior a la fecha actual, la API lo rechaza.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "2026-10-20", 
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()
    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "fecha_nacimiento" in data["campos_invalidos"]

def test_login_exitoso(client):
    """
    Prueba que enviando credenciales correctas, la API devuelve 200 OK y un Token.
    Fíjate que le pasamos 'client' como parámetro; Pytest inyectará aquí 
    automáticamente el robot que creamos en conftest.py.
    """
    
    response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    
    data = response.get_json()
    
    assert response.status_code == 200
    assert "Login exitoso" in data["message"]
    assert "token" in data

def test_login_credenciales_invalidas(client):
    """
    Prueba que enviando una contraseña incorrecta, la API bloquea el acceso con un 401.
    """
    response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "password_incorrecta"
    })
    
    data = response.get_json()
    
    assert response.status_code == 401
    assert "Usuario o contraseña incorrectos" in data["error"]
    assert "token" not in data

def test_registrar_paciente_exitoso(client):
    """
    Prueba el CU02 completo: Hace login, obtiene el token y registra un paciente.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 201
    assert "éxito" in data["message"]

def test_registrar_paciente_sin_token(client):
    """
    Prueba que si un intruso intenta registrar un paciente sin token, 
    el sistema lo bloquea automáticamente (401 Unauthorized).
    """
    response = client.post('/api/pacientes', json={
        "nombre": "Intruso",
        "apellidos": "Anónimo",
        "dni": "00000000A",
        "fecha_nacimiento": "1990-01-01",
        "direccion": "Desconocida",
        "telefono": "666777888"
    })
    
    data = response.get_json()
    
    assert response.status_code == 401
    assert "Falta el token" in data["error"]

def test_registrar_paciente_nombre_vacio(client):
    """
    Prueba que si el especialista autenticado intenta registrar un paciente pero el nombre está vacío,
    el sistema devuelve un error 400 con los campos inválidos.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "nombre" in data["campos_invalidos"]

def test_registrar_paciente_apellidos_vacio(client):
    """
    Prueba que si el especialista autenticado intenta registrar un paciente pero los apellidos están vacíos,
    el sistema devuelve un error 400 con los campos inválidos.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "apellidos" in data["campos_invalidos"]

def test_registrar_paciente_direccion_vacia(client):
    """
    Prueba que si el especialista autenticado intenta registrar un paciente pero la dirección está vacía,
    el sistema devuelve un error 400 con los campos inválidos.
    """
    login_response = client.post('/api/login', json={
        "username": "drhouse",
        "password": "123456"
    })
    token = login_response.get_json()["token"]
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1985-10-20",
        "direccion": "",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()

    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "direccion" in data["campos_invalidos"]    

def test_registrar_paciente_formato_fecha_invalida(client):
    """
    Prueba que si la fecha no tiene formato YYYY-MM-DD, la API lo rechaza.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "20-10-1985", 
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()
    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "fecha_nacimiento" in data["campos_invalidos"]  

def test_registrar_paciente_formato_fecha_invalida(client):
    """
    Prueba que si la fecha no tiene formato YYYY-MM-DD, la API lo rechaza.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "2030-10-10", 
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()
    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "fecha_nacimiento" in data["campos_invalidos"] 

def test_registrar_paciente_dni_corto_invalido(client):
    """
    Prueba que si el DNI no tiene el formato correcto, la API lo rechaza.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "123",
        "fecha_nacimiento": "1990-10-20", 
        "direccion": "Calle Mayor 1",
        "telefono": "600 111 222"
    }, headers=headers)
    
    data = response.get_json()
    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "dni" in data["campos_invalidos"]  

def test_registrar_paciente_telefono_corto_invalido(client):
    """
    Prueba que si el teléfono no tiene el formato correcto, la API lo rechaza.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1999-10-20", 
        "direccion": "Calle Mayor 1",
        "telefono": "600111"
    }, headers=headers)
    
    data = response.get_json()
    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "telefono" in data["campos_invalidos"]

def test_registrar_paciente_telefono_letras_invalido(client):
    """
    Prueba que si el teléfono no tiene el formato correcto, la API lo rechaza.
    """
    login_response = client.post('/api/login', json={"username": "drhouse", "password": "123456"})
    token = login_response.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post('/api/pacientes', json={
        "nombre": "Ana",
        "apellidos": "García",
        "dni": "12345678Z",
        "fecha_nacimiento": "1999-10-20", 
        "direccion": "Calle Mayor 1",
        "telefono": "600111ABC"
    }, headers=headers)
    
    data = response.get_json()
    assert response.status_code == 400
    assert "Los datos introducidos no son válidos" in data["error"]
    assert "telefono" in data["campos_invalidos"] 



