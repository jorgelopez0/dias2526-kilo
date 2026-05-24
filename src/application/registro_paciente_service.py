from typing import Tuple, Optional, List
from datetime import date
from src.domain.models import Paciente

class RegistroPacienteService:
    def __init__(self, paciente_repository):
        """
        Inyectamos el repositorio para guardar al paciente en la base de datos 
        una vez haya pasado todas las validaciones.
        """
        self.paciente_repository = paciente_repository

    def registerPac(
        self, nombre: str, apellidos: str, dni: str, 
        fecha_nacimiento: date, direccion: str, telefono: str,
        username_especialista: str
    ) -> Tuple[bool, Optional[List[str]]]:

        from src.infrastructure.repositories import EspecialistaRepository
        esp_repo = EspecialistaRepository()

        especialista_bd = esp_repo.get_by_username(username_especialista)
        
        if not especialista_bd:
            return False, ["El especialista autenticado ya no existe en el sistema"]
            
        if especialista_bd.especialidad != "urologo":
            return False, ["Acceso denegado: Solo los urólogos pueden registrar pacientes"]

        validData, campos_invalidos = Paciente.validData(
            nombre=nombre, 
            apellidos=apellidos, 
            dni=dni, 
            fecha_nacimiento=fecha_nacimiento, 
            direccion=direccion, 
            telefono=telefono
        )
        
        if not validData:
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