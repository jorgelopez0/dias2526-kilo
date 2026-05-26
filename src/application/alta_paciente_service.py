from typing import Tuple, Optional
from src.domain.models import Urologo


class AltaPacienteService:
    def __init__(self, procedimiento_repository, especialista_repository):
        """
        Inyectamos los repositorios necesarios para coordinar el alta del paciente.
        """
        self.procedimiento_repository = procedimiento_repository
        self.especialista_repository = especialista_repository

    def dischargePatient(self, procedimiento_id: int, username_especialista: str) -> Tuple[bool, Optional[str]]:
        especialista_bd = self.especialista_repository.getEspecialista(username_especialista)

        if not especialista_bd:
            return False, "El especialista autenticado ya no existe en el sistema"

        if not isinstance(especialista_bd, Urologo):
            return False, "Acceso denegado: Solo los urólogos pueden dar de alta a un paciente"

        procedimiento = self.procedimiento_repository.getById(procedimiento_id)

        if not procedimiento:
            return False, "El procedimiento clínico no existe"

        ok, error = procedimiento.setFinished()

        if not ok:
            return False, error

        try:
            self.procedimiento_repository.update(procedimiento)
            return True, None
        except ValueError as error_bd:
            return False, str(error_bd)
