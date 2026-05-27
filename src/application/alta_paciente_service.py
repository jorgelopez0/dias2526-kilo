from typing import Tuple, Optional
from src.domain.models import Urologo


class AltaPacienteService:
    def __init__(self, procedimiento_repository, especialista_repository):
        """
        Inyectamos los repositorios necesarios para coordinar el alta del paciente.
        """
        self.procedimiento_repository = procedimiento_repository
        self.especialista_repository = especialista_repository

    def discharge_patient(self, procedimiento_id: int, username_especialista: str) -> Tuple[bool, Optional[str]]:
        """
        Orquesta el CU07: Dar de alta al paciente.
        Equivale al mensaje 'dischargePatient' del diagrama de secuencia.
        """
        especialista_bd = self.especialista_repository.get_especialista(username_especialista)

        if not especialista_bd:
            return False, "El especialista autenticado ya no existe en el sistema"

        if not isinstance(especialista_bd, Urologo):
            return False, "Acceso denegado: Solo los urólogos pueden dar de alta a un paciente"

        procedimiento = self.procedimiento_repository.get_by_id(procedimiento_id)

        if not procedimiento:
            return False, "El procedimiento clínico no existe"

        ok, error = procedimiento.set_finished()

        if not ok:
            return False, error

        try:
            self.procedimiento_repository.update(procedimiento)
            return True, None
        except ValueError as error_bd:
            return False, str(error_bd)
