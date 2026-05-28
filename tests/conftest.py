import pytest
from datetime import date
from src.main import create_app
from src.infrastructure.database import db
from src.infrastructure.orm_models import EspecialistaORM, PacienteORM, ProcedimientoClinicoORM, AnaliticaORM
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
def analista_activo(client):
    """
    Crea un analista clínico de prueba en la base de datos y devuelve su token JWT.
    """
    analista = EspecialistaORM(
        dni="11111111A",
        nombre="Ana",
        apellidos="López",
        fecha_nacimiento=date(1980, 3, 15),
        direccion="Calle Laboratorio 5",
        telefono="611222333",
        num_colegiado="COL-0002",
        username="analopez",
        password=generate_password_hash("analista123"),
        email="ana@clinicadias.es",
        especialidad="analista_clinico"
    )
    db.session.add(analista)
    db.session.commit()

    login_response = client.post('/api/login', json={
        "username": "analopez",
        "password": "analista123"
    })
    return login_response.get_json()["token"]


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


@pytest.fixture
def analitica_pendiente(procedimiento_activo):
    """
    Crea una analítica en estado pendiente asociada al procedimiento activo de prueba.
    Devuelve el id_analitica generado.
    """
    urologo = EspecialistaORM.query.filter_by(username="drhouse").first()

    analitica = AnaliticaORM(
        procedimiento_id=procedimiento_activo,
        urologo_solicitante_id=urologo.id_especialista,
        estado="pendiente"
    )
    db.session.add(analitica)
    db.session.commit()

    return analitica.id_analitica
