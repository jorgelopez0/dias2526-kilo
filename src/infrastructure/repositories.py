from src.infrastructure.database import db
from sqlalchemy.exc import IntegrityError
from src.infrastructure.orm_models import EspecialistaORM, PacienteORM, ProcedimientoClinicoORM
from src.domain.models import Especialista, Paciente, Urologo, ProcedimientoClinico


class EspecialistaRepository:
    def get_especialista(self, username: str) -> Especialista | None:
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

    def obtener_por_id(self, id_paciente: int) -> Paciente | None:
        """
        Busca un paciente por su ID numérico.
        Transforma el modelo ORM en una entidad de Dominio pura.
        """
        orm_paciente = db.session.get(PacienteORM, id_paciente)

        if not orm_paciente:
            return None

        return Paciente(
            id_paciente=orm_paciente.id_paciente,
            nombre=orm_paciente.nombre,
            apellidos=orm_paciente.apellidos,
            dni=orm_paciente.dni,
            fecha_nacimiento=orm_paciente.fecha_nacimiento,
            direccion=orm_paciente.direccion,
            telefono=orm_paciente.telefono
        )


class ProcedimientoClinicoRepository:
    def get_by_id(self, id_procedimiento: int) -> ProcedimientoClinico | None:
        """
        Busca un procedimiento clínico por su identificador.
        Transforma el modelo ORM en una entidad de dominio pura.
        """
        orm_proc = db.session.get(ProcedimientoClinicoORM, id_procedimiento)

        if not orm_proc:
            return None

        return ProcedimientoClinico(
            id_procedimiento=orm_proc.id_procedimiento,
            paciente_id=orm_proc.paciente_id,
            urologo_id=orm_proc.urologo_id,
            estado=orm_proc.estado
        )

    def update(self, procedimiento: ProcedimientoClinico) -> None:
        """
        Persiste los cambios de estado del procedimiento.
        """
        orm_proc = db.session.get(ProcedimientoClinicoORM, procedimiento.id_procedimiento)

        if not orm_proc:
            raise ValueError(f"Procedimiento {procedimiento.id_procedimiento} no encontrado")

        orm_proc.estado = procedimiento.estado
        db.session.commit()

    def get_by_paciente_id(self, paciente_id: int) -> list[ProcedimientoClinico]:
        """
        Devuelve todos los procedimientos asociados a un paciente.
        """
        orm_procs = ProcedimientoClinicoORM.query.filter_by(paciente_id=paciente_id).all()
        return [
            ProcedimientoClinico(
                id_procedimiento=p.id_procedimiento,
                paciente_id=p.paciente_id,
                urologo_id=p.urologo_id,
                estado=p.estado
            )
            for p in orm_procs
        ]

    def guardar(self, procedimiento: ProcedimientoClinico) -> None:
        """
        Persiste un nuevo procedimiento clínico en la base de datos.
        """
        orm_proc = ProcedimientoClinicoORM(
            paciente_id=procedimiento.paciente_id,
            urologo_id=procedimiento.urologo_id,
            estado=procedimiento.estado
        )
        db.session.add(orm_proc)
        db.session.commit()
        procedimiento.id_procedimiento = orm_proc.id_procedimiento
