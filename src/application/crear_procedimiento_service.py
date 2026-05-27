from typing import Tuple, Optional
from src.domain.models import Paciente, ProcedimientoClinico


class CrearProcedimientoService:
    def __init__(self, paciente_repository, procedimiento_repository):
        """
        Inyectamos los repositorios necesarios para orquestar la creación del procedimiento.
        """
        self.paciente_repository = paciente_repository
        self.procedimiento_repository = procedimiento_repository

    def ejecutar(self, id_paciente: int, urologo_id: int) -> Tuple[bool, Optional[str], Optional[ProcedimientoClinico]]:
        """
        Orquesta el CU03: Crear Procedimiento Clínico.
        Devuelve (éxito, mensaje de error, procedimiento creado).
        """
        paciente = self.paciente_repository.obtener_por_id(id_paciente)

        if not paciente:
            return False, "El paciente especificado no existe en el sistema.", None

        if paciente.tiene_procedimiento_activo():
            return False, "El paciente ya tiene un procedimiento activo.", None

        nuevo_procedimiento = ProcedimientoClinico(
            paciente_id=id_paciente,
            urologo_id=urologo_id
        )

        paciente.asociar_procedimiento(nuevo_procedimiento)

        try:
            self.procedimiento_repository.guardar(nuevo_procedimiento)
            return True, None, nuevo_procedimiento
        except Exception as e:
            return False, f"Error al guardar en base de datos: {str(e)}", None
