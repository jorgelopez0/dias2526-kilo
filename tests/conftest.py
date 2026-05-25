import pytest
from datetime import date
from src.main import create_app
from src.infrastructure.database import db
from src.infrastructure.orm_models import EspecialistaORM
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