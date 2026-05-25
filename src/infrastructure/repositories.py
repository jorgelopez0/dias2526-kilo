from src.infrastructure.database import db
from src.infrastructure.orm_models import EspecialistaORM, PacienteORM
from src.domain.models import Especialista, Paciente, Urologo
from sqlalchemy.exc import IntegrityError

class EspecialistaRepository:
    def getEspecialista(self, username: str) -> Especialista | None:
        """
        Busca un especialista por su username en PostgreSQL.
        Transforma el modelo ORM en una entidad de Dominio pura.
        """
        
        orm_especialista = EspecialistaORM.query.filter_by(username=username).first()
        
        if not orm_especialista:
            return None
        
        if orm_especialista.especialidad == "urologo":
            return Urologo(
                id_especialista=orm_especialista.id_especialista,
                dni=orm_especialista.dni,
                nombre=orm_especialista.nombre,
                apellidos=orm_especialista.apellidos,
                fecha_nacimiento=orm_especialista.fecha_nacimiento,
                direccion=orm_especialista.direccion,              
                telefono=orm_especialista.telefono,                
                num_colegiado=orm_especialista.num_colegiado,
                username=orm_especialista.username,
                password=orm_especialista.password,
                email=orm_especialista.email
            )
        
        return Especialista(
            id_especialista=orm_especialista.id_especialista,
            dni=orm_especialista.dni,
            nombre=orm_especialista.nombre,
            apellidos=orm_especialista.apellidos,
            fecha_nacimiento=orm_especialista.fecha_nacimiento,
            direccion=orm_especialista.direccion,              
            telefono=orm_especialista.telefono,                
            num_colegiado=orm_especialista.num_colegiado,
            username=orm_especialista.username,
            password=orm_especialista.password,
            email=orm_especialista.email
        )

class PacienteRepository:
    def save(self, paciente: Paciente) -> None:
        """
        Guarda un nuevo paciente en la base de datos PostgreSQL.
        Transforma la entidad de Dominio en un modelo ORM.
        """

        orm_paciente = PacienteORM(
            dni=paciente.dni,
            nombre=paciente.nombre,
            apellidos=paciente.apellidos,
            fecha_nacimiento=paciente.fecha_nacimiento,
            direccion=paciente.direccion,
            telefono=paciente.telefono
        )
        
        try:
            db.session.add(orm_paciente)
            db.session.commit()
            paciente.id_paciente = orm_paciente.id_paciente
        except IntegrityError:
            db.session.rollback()
            raise ValueError(f"Ya existe un paciente con el DNI {paciente.dni}")