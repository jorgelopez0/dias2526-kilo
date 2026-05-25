from src.main import create_app
from datetime import date
from src.infrastructure.database import db
from src.infrastructure.orm_models import EspecialistaORM
from werkzeug.security import generate_password_hash

def poblar_base_de_datos():
    
    app = create_app()
    
    with app.app_context():
        existente = EspecialistaORM.query.filter_by(username="drhouse").first()
        
        if existente:
            print("⚠️ El usuario 'drhouse' ya existe en la base de datos.")
            return

        password_plana = "123456"
        password_encriptada = generate_password_hash(password_plana)
        
        medico_prueba = EspecialistaORM(
            dni="12345678Z",
            nombre="Gregory",
            apellidos="House",
            fecha_nacimiento=date(1959, 6, 11), 
            direccion="Calle Princeton 123",    
            telefono="600999888",
            num_colegiado="COL-0001",
            username="drhouse",
            password=password_encriptada,
            email="house@clinicadias.es",
            especialidad="urologo"
        )
        
        db.session.add(medico_prueba)
        db.session.commit()
        
        print("Médico de prueba creado con éxito")
        print(f"Username: drhouse")
        print(f"Password: {password_plana}")

if __name__ == "__main__":
    poblar_base_de_datos()