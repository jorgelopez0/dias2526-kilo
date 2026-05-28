from typing import Tuple, Optional
from src.domain.models import InformeClinicoInicial, Analitica, Urologo


class RegistrarInformeService:
    def __init__(self, procedimiento_repository, informe_repository, analitica_repository, especialista_repository):
        """
        Inyectamos los repositorios necesarios para registrar el informe clínico inicial.
        """
        self.procedimiento_repository = procedimiento_repository
        self.informe_repository = informe_repository
        self.analitica_repository = analitica_repository
        self.especialista_repository = especialista_repository

    def ejecutar(self, procedimiento_id: int, username: str, antecedentes: str, sintomas: str, exploracion: str) -> Tuple[bool, Optional[str]]:
        """
        Orquesta el CU04: Registrar Informe Clínico Inicial y generar analítica pendiente.
        Equivale al mensaje 'guardarInformeInicial' del diagrama de secuencia.
        """
        especialista = self.especialista_repository.get_especialista(username)

        if not especialista:
            return False, "El especialista autenticado ya no existe en el sistema."

        if not isinstance(especialista, Urologo):
            return False, "Acceso denegado: Solo los urólogos pueden registrar informes clínicos."

        procedimiento = self.procedimiento_repository.obtener_por_id(procedimiento_id)

        if not procedimiento:
            return False, "El procedimiento especificado no existe."

        informe_existente = self.informe_repository.get_by_procedimiento_id(procedimiento_id)
        if informe_existente:
            return False, "Este procedimiento ya tiene un informe inicial registrado."

        if procedimiento.estado != "activo":
            return False, "No se puede añadir un informe a un procedimiento finalizado."

        nuevo_informe = InformeClinicoInicial(
            procedimiento_id=procedimiento_id,
            urologo_id=especialista.id_especialista,
            antecedentes=antecedentes,
            sintomas=sintomas,
            exploracion=exploracion
        )

        nueva_analitica = Analitica(
            procedimiento_id=procedimiento_id,
            urologo_solicitante_id=especialista.id_especialista
        )

        try:
            self.informe_repository.guardar(nuevo_informe)
            self.analitica_repository.guardar(nueva_analitica)
            return True, None
        except Exception as e:
            return False, f"Error al guardar en base de datos: {str(e)}"
