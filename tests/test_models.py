from datetime import date
from src.domain.models import Paciente

def test_validData_paciente_correcto():
    """
    Prueba que un paciente con datos perfectos pasa la validación sin errores.
    """
    es_valido, errores = Paciente.validData(
        nombre="Juan",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123456"
    )
    
    assert es_valido is True
    assert errores is None

def test_validData_paciente_dni_invalido():
    """
    Prueba que si el DNI es corto, la validación falla y devuelve 'dni' en los errores.
    """
    es_valido, errores = Paciente.validData(
        nombre="Juan",
        apellidos="Pérez",
        dni="1234",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123456"
    )
    
    assert es_valido is False
    assert errores is not None
    assert "dni" in errores

def test_validData_paciente_fecha_nacimiento_invalida():
    """
    Prueba que si la fecha de nacimiento es inválida, la validación falla y devuelve 'fecha_nacimiento' en los errores.
    """
    es_valido, errores = Paciente.validData(
        nombre="Juan",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(2030, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123456"
    )

    assert es_valido is False
    assert errores is not None
    assert "fecha_nacimiento" in errores

def test_validData_paciente_telefono_corto_invalido():
    """
    Prueba que si el teléfono es corto, la validación falla y devuelve 'telefono' en los errores.
    """
    es_valido, errores = Paciente.validData(
        nombre="Juan",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123"
    )

    assert es_valido is False
    assert errores is not None
    assert "telefono" in errores

def test_validData_paciente_telefono_letra_invalido():
    """
    Prueba que si el teléfono contiene letras, la validación falla y devuelve 'telefono' en los errores.
    """
    es_valido, errores = Paciente.validData(
        nombre="Juan",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123ABC"
    )

    assert es_valido is False
    assert errores is not None
    assert "telefono" in errores

def test_validData_paciente_campos_vacios():
    """
    Prueba que si nombre, apellidos o dirección están vacíos, la validación falla.
    """
    # nombre vacío
    es_valido, errores = Paciente.validData(
        nombre="", 
        apellidos="Pérez", 
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15), 
        direccion="Calle Mayor 10", 
        telefono="600123456"
    )
    assert es_valido is False
    assert "nombre" in errores

    # apellidos vacíos
    es_valido, errores = Paciente.validData(
        nombre="Juan", 
        apellidos="", 
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15), 
        direccion="Calle Mayor 10", 
        telefono="600123456"
    )
    assert es_valido is False
    assert "apellidos" in errores

    # dirección vacía
    es_valido, errores = Paciente.validData(
        nombre="Juan", 
        apellidos="Pérez", 
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15), 
        direccion="", 
        telefono="600123456"
    )
    assert es_valido is False
    assert "direccion" in errores

def test_validData_paciente_telefono_con_espacios_es_valido():
    """
    Prueba que un teléfono válido que contiene espacios no sea rechazado.
    """
    es_valido, errores = Paciente.validData(
        nombre="Juan", 
        apellidos="Pérez", 
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15), 
        direccion="Calle Mayor 10", 
        telefono="600 123 456"
    )
    assert es_valido is True
    assert errores is None

def test_validData_paciente_todos_los_campos_invalidos():
    """
    Prueba que si todos los campos son incorrectos, la lista de errores los incluye todos.
    """
    es_valido, errores = Paciente.validData(
        nombre="",                  
        apellidos="",               
        dni="123",                  
        fecha_nacimiento=date(2050, 1, 1), 
        direccion="",               
        telefono="ABC"              
    )
    
    assert es_valido is False
    assert len(errores) == 6
    assert all(campo in errores for campo in ["nombre", "apellidos", "dni", "fecha_nacimiento", "direccion", "telefono"])