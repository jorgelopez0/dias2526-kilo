from datetime import date
from src.domain.models import Paciente, ProcedimientoClinico, InformeClinicoInicial, Analitica


def test_valid_data_paciente_correcto():
    """
    Prueba que un paciente con datos perfectos pasa la validación sin errores.
    """
    es_valido, errores = Paciente.valid_data(
        nombre="Juan",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123456"
    )

    assert es_valido is True
    assert errores is None


def test_valid_data_paciente_dni_invalido():
    """
    Prueba que si el DNI es corto, la validación falla y devuelve 'dni' en los errores.
    """
    es_valido, errores = Paciente.valid_data(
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


def test_valid_data_paciente_fecha_nacimiento_invalida():
    """
    Prueba que si la fecha de nacimiento es inválida, la validación falla.
    """
    es_valido, errores = Paciente.valid_data(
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


def test_valid_data_paciente_telefono_corto_invalido():
    """
    Prueba que si el teléfono es corto, la validación falla.
    """
    es_valido, errores = Paciente.valid_data(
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


def test_valid_data_paciente_telefono_letra_invalido():
    """
    Prueba que si el teléfono contiene letras, la validación falla.
    """
    es_valido, errores = Paciente.valid_data(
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


def test_valid_data_paciente_campos_vacios():
    """
    Prueba que si nombre, apellidos o dirección están vacíos, la validación falla.
    """
    es_valido, errores = Paciente.valid_data(
        nombre="",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123456"
    )
    assert es_valido is False
    assert "nombre" in errores

    es_valido, errores = Paciente.valid_data(
        nombre="Juan",
        apellidos="",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600123456"
    )
    assert es_valido is False
    assert "apellidos" in errores

    es_valido, errores = Paciente.valid_data(
        nombre="Juan",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="",
        telefono="600123456"
    )
    assert es_valido is False
    assert "direccion" in errores


def test_valid_data_paciente_telefono_con_espacios_es_valido():
    """
    Prueba que un teléfono válido que contiene espacios no sea rechazado.
    """
    es_valido, errores = Paciente.valid_data(
        nombre="Juan",
        apellidos="Pérez",
        dni="87654321X",
        fecha_nacimiento=date(1990, 5, 15),
        direccion="Calle Mayor 10",
        telefono="600 123 456"
    )
    assert es_valido is True
    assert errores is None


def test_valid_data_paciente_todos_los_campos_invalidos():
    """
    Prueba que si todos los campos son incorrectos, la lista de errores los incluye todos.
    """
    es_valido, errores = Paciente.valid_data(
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

def test_paciente_tiene_procedimiento_activo():
    """CU03: Verifica que detecta si el paciente ya tiene un procedimiento abierto"""
    # 1. Paciente nuevo sin procedimientos
    paciente = Paciente(nombre="Juan", apellidos="García", dni="12345678A", fecha_nacimiento=None, direccion="Calle Falsa", telefono="123456789")
    assert paciente.tiene_procedimiento_activo() is False

    # 2. Le añadimos un procedimiento activo
    proc_activo = ProcedimientoClinico(paciente_id=1, urologo_id=1, estado="activo")
    paciente.asociar_procedimiento(proc_activo)
    assert paciente.tiene_procedimiento_activo() is True

    # 3. Si el procedimiento está finalizado, debería devolver False
    proc_activo.estado = "finalizado"
    assert paciente.tiene_procedimiento_activo() is False

def test_procedimiento_registrar_actuaciones_valido():
    """CU04: Verifica que se pueden registrar actuaciones si está activo y no tiene informe previo"""
    proc = ProcedimientoClinico(paciente_id=1, urologo_id=1, estado="activo")
    informe = InformeClinicoInicial(procedimiento_id=1, urologo_id=1, antecedentes="Ninguno", sintomas="Dolor", exploracion="Normal")
    analitica = Analitica(procedimiento_id=1, urologo_solicitante_id=1)

    exito, error = proc.registrar_actuaciones(informe, analitica)
    
    assert exito is True
    assert error is None
    assert proc.informe == informe
    assert len(proc.analiticas) == 1

def test_procedimiento_registrar_actuaciones_invalido():
    """CU04: Verifica que falla si el procedimiento está cerrado o ya tiene informe"""
    proc = ProcedimientoClinico(paciente_id=1, urologo_id=1, estado="finalizado")
    informe = InformeClinicoInicial(procedimiento_id=1, urologo_id=1, antecedentes="N", sintomas="S", exploracion="E")
    analitica = Analitica(procedimiento_id=1, urologo_solicitante_id=1)

    # Intento 1: Procedimiento finalizado
    exito, error = proc.registrar_actuaciones(informe, analitica)
    assert exito is False
    assert "finalizado" in error

    # Intento 2: Procedimiento ya tiene informe
    proc.estado = "activo"
    proc.informe = informe # Le forzamos un informe previo
    exito2, error2 = proc.registrar_actuaciones(informe, analitica)
    assert exito2 is False
    assert "ya tiene un informe" in error2
