from typing import Tuple, Optional
from src.domain.models import InformeClinicoInicial, Analitica

class RegistrarInformeService:
    def __init__(self, procedimiento_repository, informe_repository, analitica_repository):
        # Inyectamos los 3 repositorios necesarios
        self.procedimiento_repository = procedimiento_repository
        self.informe_repository = informe_repository
        self.analitica_repository = analitica_repository

    def ejecutar(self, procedimiento_id: int, urologo_id: int, antecedentes: str, sintomas: str, exploracion: str) -> Tuple[bool, Optional[str]]:
        """
        Orquesta el CU04: Registrar Informe Clínico Inicial y generar analítica.
        """
        # 1. Recuperamos el procedimiento activo
        procedimiento = self.procedimiento_repository.obtener_por_id(procedimiento_id)
        
        if not procedimiento:
            return False, "El procedimiento especificado no existe."

        # 2. Instanciamos las nuevas entidades puras (Los <<create>> de tu diagrama)
        nuevo_informe = InformeClinicoInicial(
            procedimiento_id=procedimiento_id,
            urologo_id=urologo_id,
            antecedentes=antecedentes,
            sintomas=sintomas,
            exploracion=exploracion
        )
        
        nueva_analitica = Analitica(
            procedimiento_id=procedimiento_id,
            urologo_id=urologo_id
            # El estado "pendiente" ya viene por defecto en la dataclass
        )

        # 3. Vinculamos las actuaciones usando la lógica del dominio
        exito, error = procedimiento.registrar_actuaciones(nuevo_informe, nueva_analitica)
        
        if not exito:
            return False, error

        # 4. Persistimos los cambios en la base de datos
        try:
            self.informe_repository.guardar(nuevo_informe)
            self.analitica_repository.guardar(nueva_analitica)
            return True, None
        except Exception as e:
            return False, f"Error al guardar en base de datos: {str(e)}"