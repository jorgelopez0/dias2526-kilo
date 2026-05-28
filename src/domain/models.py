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
    informe: Optional[InformeClinicoInicial] = None
    analiticas: list['Analitica'] = field(default_factory=list)

    def set_finished(self) -> tuple[bool, Optional[str]]:
        """
        Marca el procedimiento clínico como finalizado (CU07).
        """
        if self.estado == "finalizado":
            return False, "El procedimiento ya está finalizado"
        self.estado = "finalizado"
        return True, None
    
    def registrar_actuaciones(self, nuevo_informe: InformeClinicoInicial, nueva_analitica: Analitica) -> tuple[bool, Optional[str]]:
        """
        Asocia el informe y la analítica automática al procedimiento.
        Equivale al mensaje 'asociarActuaciones' de tu diagrama de secuencia.
        """
        if self.estado != "activo":
            return False, "No se puede añadir un informe a un procedimiento finalizado."
        
        if self.informe is not None:
            return False, "Este procedimiento ya tiene un informe inicial registrado."

        self.informe = nuevo_informe
        self.analiticas.append(nueva_analitica)
        return True, None
@dataclass
class AnalistaClinico(Especialista):
    especialidad: str = "analista_clinico"

@dataclass
class Analitica:
    procedimiento_id: int
    estado: str = "pendiente"
    id_analitica: Optional[int] = None
    urologo_solicitante_id: int
    analista_id: Optional[int] = None
    fecha_realizacion: Optional[date] = None
    psa: Optional[float] = None
    leucocitos: Optional[int] = None
    hemoglobina: Optional[float] = None
    hematocrito: Optional[float] = None
    plaquetas: Optional[int] = None
    creatinina: Optional[float] = None
    glucosa: Optional[float] = None
    colesterol: Optional[float] = None
    observaciones: Optional[str] = None

    def registrar_resultados(self, analista_id: int, fecha_realizacion: date, psa: float, leucocitos: int, hemoglobina: float, hematocrito: float, plaquetas: int, creatinina: float, glucosa: float, colesterol: float, observaciones: str) -> tuple[bool, Optional[list[str]]]:
        """
        Registra los resultados de la analítica validando que los valores sean correctos (CU05).
        Equivale al mensaje 'registrarResultados' del diagrama de secuencia.
        """
        if self.estado == "completada":
            return False, ["La analítica ya tiene resultados registrados"]

        campos_invalidos = []
        if psa < 0:
            campos_invalidos.append("psa")
        if leucocitos < 0:
            campos_invalidos.append("leucocitos")
        if hemoglobina < 0:
            campos_invalidos.append("hemoglobina")
        if not (0 <= hematocrito <= 100):
            campos_invalidos.append("hematocrito")
        if plaquetas < 0:
            campos_invalidos.append("plaquetas")
        if creatinina < 0:
            campos_invalidos.append("creatinina")
        if glucosa < 0:
            campos_invalidos.append("glucosa")
        if colesterol < 0:
            campos_invalidos.append("colesterol")

        if campos_invalidos:
            return False, campos_invalidos

        self.analista_id = analista_id
        self.fecha_realizacion = fecha_realizacion
        self.psa = psa
        self.leucocitos = leucocitos
        self.hemoglobina = hemoglobina
        self.hematocrito = hematocrito
        self.plaquetas = plaquetas
        self.creatinina = creatinina
        self.glucosa = glucosa
        self.colesterol = colesterol
        self.observaciones = observaciones
        self.estado = "completada"
        return True, None

@dataclass
class InformeClinicoInicial:
    procedimiento_id: int
    urologo_id: int
    antecedentes: str
    sintomas: str
    exploracion: str
    id_informe: Optional[int] = None
