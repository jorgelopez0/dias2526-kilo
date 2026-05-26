from typing import Tuple, Optional
from src.domain.models import Urologo


class ConsultaProcedimientoService:
    def __init__(self, procedimiento_repository, especialista_repository):
        """
        Inyectamos los repositorios necesarios para consultar procedimientos.
        """
        self.procedimiento_repository = procedimiento_repository
        self.especialista_repository = especialista_repository

    def get_procedure(self, procedimiento_id: int, username_especialista: str) -> Tuple[bool, Optional[str], Optional[dict]]:
        """
        Orquesta el CU06: Consultar un procedimiento clínico por su identificador.
        Equivale al mensaje 'getProcedure' del diagrama de secuencia.
        """
        especialista_bd = self.especialista_repository.get_especialista(username_especialista)

        if not especialista_bd:
            return False, "El especialista autenticado ya no existe en el sistema", None

        if not isinstance(especialista_bd, Urologo):
            return False, "Acceso denegado: Solo los urólogos pueden consultar procedimientos", None

        procedimiento = self.procedimiento_repository.get_by_id(procedimiento_id)

        if not procedimiento:
            return False, "El procedimiento clínico no existe", None

        return True, None, {
            "id_procedimiento": procedimiento.id_procedimiento,
            "paciente_id": procedimiento.paciente_id,
            "urologo_id": procedimiento.urologo_id,
            "estado": procedimiento.estado
        }

    def get_procedures_by_patient(self, paciente_id: int, username_especialista: str) -> Tuple[bool, Optional[str], Optional[list]]:
        """
        Devuelve todos los procedimientos asociados a un paciente.
        Equivale al mensaje 'getProceduresByPatient' del diagrama de secuencia.
        """
        especialista_bd = self.especialista_repository.get_especialista(username_especialista)

        if not especialista_bd:
            return False, "El especialista autenticado ya no existe en el sistema", None

        if not isinstance(especialista_bd, Urologo):
            return False, "Acceso denegado: Solo los urólogos pueden consultar procedimientos", None

        procedimientos = self.procedimiento_repository.get_by_paciente_id(paciente_id)

        return True, None, [
            {
                "id_procedimiento": p.id_procedimiento,
                "paciente_id": p.paciente_id,
                "urologo_id": p.urologo_id,
                "estado": p.estado
            }
            for p in procedimientos
        ]
