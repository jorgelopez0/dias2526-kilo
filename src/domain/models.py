from dataclasses import dataclass, field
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
    
    def check_password(self, password_plana: str) -> bool:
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
    procedimientos: list['ProcedimientoClinico'] = field(default_factory=list)     
    
    @staticmethod
    def valid_data(nombre: str, apellidos: str, dni: str, fecha_nacimiento: date, direccion: str, telefono: str) -> tuple[bool, Optional[list[str]]]:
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
    
    def tiene_procedimiento_activo(self) -> bool:
        """
        Comprueba si el paciente ya tiene un procedimiento en estado activo (CU03)
        Equivale al mensaje 'tieneProcedimientoActivo()' del diagrama de secuencia
        """
        for proc in self.procedimientos:
            if proc.estado == "activo":
                return True
        return False

    def asociar_procedimiento(self, procedimiento: 'ProcedimientoClinico') -> None:
        """
        Añade un nuevo procedimiento a la lista del paciente en memoria
        """
        self.procedimientos.append(procedimiento)

@dataclass
class ProcedimientoClinico:
    paciente_id: int
    urologo_id: int
    estado: str = "activo"
    id_procedimiento: Optional[int] = None

    def set_finished(self) -> tuple[bool, Optional[str]]:
        """
        Marca el procedimiento clínico como finalizado (CU07).
        """
        if self.estado == "finalizado":
            return False, "El procedimiento ya está finalizado"
        self.estado = "finalizado"
        return True, None