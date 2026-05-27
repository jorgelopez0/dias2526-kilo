from typing import Tuple, Optional, List
from datetime import date
from src.domain.models import Paciente, Urologo


class RegistroPacienteService:
    def __init__(self, paciente_repository, especialista_repository):
        """
        Inyectamos el repositorio para guardar al paciente en la base de datos
        una vez haya pasado todas las validaciones.
        """
        self.paciente_repository = paciente_repository
        self.especialista_repository = especialista_repository

    def register_pac(self, nombre: str, apellidos: str, dni: str, fecha_nacimiento: date, direccion: str, telefono: str, username_especialista: str) -> Tuple[bool, Optional[List[str]]]:
        """
        Orquesta el CU02: Registrar paciente.
        Equivale al mensaje 'registerPac' del diagrama de secuencia.
        """
        especialista_bd = self.especialista_repository.get_especialista(username_especialista)

        if not especialista_bd:
            return False, ["El especialista autenticado ya no existe en el sistema"]

        if not isinstance(especialista_bd, Urologo):
            return False, ["Acceso denegado: Solo los urólogos pueden registrar pacientes"]

        valid_data, campos_invalidos = Paciente.valid_data(
            nombre=nombre,
            apellidos=apellidos,
            dni=dni,
            fecha_nacimiento=fecha_nacimiento,
            direccion=direccion,
            telefono=telefono
        )

        if not valid_data:
            return False, campos_invalidos

        nuevo_paciente = Paciente(
            nombre=nombre,
            apellidos=apellidos,
            dni=dni,
            fecha_nacimiento=fecha_nacimiento,
            direccion=direccion,
            telefono=telefono
        )

        try:
            self.paciente_repository.save(nuevo_paciente)
            return True, []
        except ValueError as error_bd:
            return False, [str(error_bd)]
