import pytest
from datetime import date
from src.main import create_app
from src.infrastructure.database import db
from src.infrastructure.orm_models import EspecialistaORM, PacienteORM, ProcedimientoClinicoORM
from werkzeug.security import generate_password_hash

@pytest.fixture
def client():
    """
    Este 'fixture' prepara el entorno antes de cada test.
    Crea una app de Flask en modo prueba y una base de datos vacía en la memoria RAM.
    """
    app = create_app(test_config=True)
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            
            medico_prueba = EspecialistaORM(
                dni="12345678Z",
                nombre="Gregory",
                apellidos="House",
                fecha_nacimiento=date(1959, 6, 11), 
                direccion="Calle Princeton 123",    
                telefono="600999888",               
                num_colegiado="COL-0001",
                username="drhouse",
                password=generate_password_hash("123456"),
                email="house@clinicadias.es",
                especialidad="urologo"
            )
            db.session.add(medico_prueba)
            db.session.commit()
            
            yield client
            
            db.drop_all()

@pytest.fixture
def procedimiento_activo(client):
    """
    Crea un paciente y un procedimiento clínico activo asociado al urólogo de prueba.
    Devuelve el id_procedimiento generado para que el test lo use en la URL.
    """
    urologo = EspecialistaORM.query.filter_by(username="drhouse").first()

    paciente = PacienteORM(
        dni="99999999A",
        nombre="Paciente",
        apellidos="Prueba",
        fecha_nacimiento=date(1980, 1, 1),
        direccion="Calle Test 1",
        telefono="600000000"
    )
    db.session.add(paciente)
    db.session.commit()

    procedimiento = ProcedimientoClinicoORM(
        paciente_id=paciente.id_paciente,
        urologo_id=urologo.id_especialista,
        estado="activo"
    )
    db.session.add(procedimiento)
    db.session.commit()

    return procedimiento.id_procedimiento