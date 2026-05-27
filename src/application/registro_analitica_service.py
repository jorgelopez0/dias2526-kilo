from datetime import date
from typing import Tuple, Optional
from src.domain.models import AnalistaClinico


class RegistroAnaliticaService:
    def __init__(self, analitica_repository, especialista_repository):
        """
        Inyectamos los repositorios necesarios para gestionar las analíticas.
        """
        self.analitica_repository = analitica_repository
        self.especialista_repository = especialista_repository

    def get_pendientes(self, username: str) -> Tuple[bool, Optional[str], Optional[list]]:
        """
        Orquesta la primera parte del CU05: listar analíticas pendientes.
        Equivale al mensaje 'accessPendingAnalyticsInterface' del diagrama de secuencia.
        """
        especialista = self.especialista_repository.get_especialista(username)

        if not especialista:
            return False, "El especialista autenticado ya no existe en el sistema", None

        if not isinstance(especialista, AnalistaClinico):
            return False, "Acceso denegado: Solo los analistas clínicos pueden ver analíticas pendientes", None

        analiticas = self.analitica_repository.get_pendientes()

        return True, None, [
            {
                "id_analitica": a.id_analitica,
                "procedimiento_id": a.procedimiento_id,
                "estado": a.estado
            }
            for a in analiticas
        ]

    def registrar_resultados(self, analitica_id: int, fecha_realizacion: date, psa: float, leucocitos: int, hemoglobina: float, hematocrito: float, plaquetas: int, creatinina: float, glucosa: float, colesterol: float, observaciones: str, username: str) -> Tuple[bool, Optional[str], Optional[list]]:
        """
        Orquesta la segunda parte del CU05: registrar resultados de una analítica.
        Equivale al mensaje 'registerResults' del diagrama de secuencia.
        """
        especialista = self.especialista_repository.get_especialista(username)

        if not especialista:
            return False, "El especialista autenticado ya no existe en el sistema", None

        if not isinstance(especialista, AnalistaClinico):
            return False, "Acceso denegado: Solo los analistas clínicos pueden registrar resultados", None

        analitica = self.analitica_repository.get_by_id(analitica_id)

        if not analitica:
            return False, "La analítica no existe", None

        ok, campos_invalidos = analitica.registrar_resultados(
            analista_id=especialista.id_especialista,
            fecha_realizacion=fecha_realizacion,
            psa=psa,
            leucocitos=leucocitos,
            hemoglobina=hemoglobina,
            hematocrito=hematocrito,
            plaquetas=plaquetas,
            creatinina=creatinina,
            glucosa=glucosa,
            colesterol=colesterol,
            observaciones=observaciones
        )

        if not ok:
            return False, "Los datos de la analítica no son válidos", campos_invalidos

        self.analitica_repository.update(analitica)
        return True, None, None
