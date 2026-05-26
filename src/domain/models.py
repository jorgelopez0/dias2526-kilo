from dataclasses import dataclass
from datetime import date
from typing import Optional
from werkzeug.security import check_password_hash

@dataclass
class Especialista:
    dni: str               
    nombre: str
    apellidos: str
    fecha_nacimiento: date
    direccion: str
    telefono: str
    num_colegiado: str
    username: str
    password: str   # hash
    email: str
    id_especialista: Optional[int] = None  
    
    def checkPassword(self, password_plana: str) -> bool:
        """
        Verifica de forma criptográficamente segura si la contraseña plana 
        coincide con el hash guardado en el sistema.
        """
        return check_password_hash(self.password, password_plana)
    
@dataclass
class Urologo(Especialista):
    especialidad: str = "urologo"

@dataclass
class Paciente:
    nombre: str
    apellidos: str
    dni: str
    fecha_nacimiento: date
    direccion: str
    telefono: str
    id_paciente: Optional[int] = None      
    
    @staticmethod
    def validData(nombre: str, apellidos: str, dni: str, fecha_nacimiento: date, direccion: str, telefono: str) -> tuple[bool, Optional[list[str]]]:
        """
        Valida que los datos del paciente sean correctos (CU02).
        Equivale al mensaje 'validData' del diagrama de secuencia.
        """
        campos_invalidos = []
        
        if not nombre:
            campos_invalidos.append("nombre")
            
        if not apellidos:
            campos_invalidos.append("apellidos")

        if not dni or len(dni) != 9:
            campos_invalidos.append("dni")
            
        if not fecha_nacimiento or fecha_nacimiento >= date.today():
            campos_invalidos.append("fecha_nacimiento")

        if not direccion:
            campos_invalidos.append("direccion")
            
        if not telefono or not len(telefono.replace(" ", "")) >= 7 or not telefono.replace(" ", "").isdigit(): 
            campos_invalidos.append("telefono")
            

            
        es_valido = len(campos_invalidos) == 0
        return es_valido, campos_invalidos if not es_valido else None

@dataclass
class ProcedimientoClinico:
    paciente_id: int
    urologo_id: int
    estado: str = "activo"
    id_procedimiento: Optional[int] = None

    def setFinished(self) -> tuple[bool, Optional[str]]:
        """
        Marca el procedimiento clínico como finalizado (CU07).
        """
        if self.estado == "finalizado":
            return False, "El procedimiento ya está finalizado"
        self.estado = "finalizado"
        return True, None