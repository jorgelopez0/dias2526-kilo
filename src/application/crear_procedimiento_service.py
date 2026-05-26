# src/application/crear_procedimiento_service.py
from typing import Tuple, Optional
from src.domain.models import Paciente, ProcedimientoClinico

class CrearProcedimientoService:
    def __init__(self, paciente_repository, procedimiento_repository):
        # Inyección de dependencias (los repositorios reales de la capa de infraestructura)
        self.paciente_repository = paciente_repository
        self.procedimiento_repository = procedimiento_repository

    def ejecutar(self, id_paciente: int, urologo_id: int) -> Tuple[bool, Optional[str], Optional[ProcedimientoClinico]]:
        """
        Orquesta el CU03: Crear Procedimiento Clínico.
        Devuelve: (Éxito?, Mensaje de error (si lo hay), Procedimiento creado (si éxito))
        """
        # Obtenemos el paciente de la BD
        paciente = self.paciente_repository.obtener_por_id(id_paciente)
        
        if not paciente:
            return False, "El paciente especificado no existe en el sistema.", None

        # Comprobación estricta
        if paciente.tiene_procedimiento_activo():
            # Flujo alternativo: abortamos
            return False, "El paciente ya tiene un procedimiento activo.", None

        # Instanciamos el nuevo procedimiento
        nuevo_procedimiento = ProcedimientoClinico(
            paciente_id=id_paciente,
            urologo_id=urologo_id
        )

        # 4. Vinculamos en memoria
        paciente.asociar_procedimiento(nuevo_procedimiento)

        # 5. Persistimos los datos a través de los repositorios
        try:
            self.procedimiento_repository.guardar(nuevo_procedimiento)
            return True, None, nuevo_procedimiento
        except Exception as e:
            # Captura de seguridad por si falla la base de datos
            return False, f"Error al guardar en base de datos: {str(e)}", None