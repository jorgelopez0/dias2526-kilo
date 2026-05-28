from src.infrastructure.database import db

class EspecialistaORM(db.Model):
    __tablename__ = 'especialistas'

    id_especialista = db.Column(db.Integer, primary_key=True, autoincrement=True)
    dni = db.Column(db.String(15), unique=True, nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(150), nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=False)
    direccion = db.Column(db.String(255), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    num_colegiado = db.Column(db.String(50), unique=True, nullable=False)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    especialidad = db.Column(db.String(50), nullable=False)

class PacienteORM(db.Model):
    __tablename__ = 'pacientes'

    id_paciente = db.Column(db.Integer, primary_key=True, autoincrement=True)
    dni = db.Column(db.String(15), unique=True, nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(150), nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=False)
    direccion = db.Column(db.String(255), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)

class ProcedimientoClinicoORM(db.Model):
    __tablename__ = 'procedimientos_clinicos'

    id_procedimiento = db.Column(db.Integer, primary_key=True, autoincrement=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey('pacientes.id_paciente'), nullable=False)
    urologo_id = db.Column(db.Integer, db.ForeignKey('especialistas.id_especialista'), nullable=False)
    estado = db.Column(db.String(20), nullable=False, default="activo")

class InformeClinicoInicialORM(db.Model):
    __tablename__ = 'informes_clinicos'

    id_informe = db.Column(db.Integer, primary_key=True, autoincrement=True)
    procedimiento_id = db.Column(db.Integer, db.ForeignKey('procedimientos_clinicos.id_procedimiento'), nullable=False, unique=True)
    urologo_id = db.Column(db.Integer, db.ForeignKey('especialistas.id_especialista'), nullable=False)
    antecedentes = db.Column(db.Text, nullable=False)
    sintomas = db.Column(db.Text, nullable=False)
    exploracion = db.Column(db.Text, nullable=False)

class AnaliticaORM(db.Model):
    __tablename__ = 'analiticas'

    id_analitica = db.Column(db.Integer, primary_key=True, autoincrement=True)
    procedimiento_id = db.Column(db.Integer, db.ForeignKey('procedimientos_clinicos.id_procedimiento'), nullable=False)
    urologo_solicitante_id = db.Column(db.Integer, db.ForeignKey('especialistas.id_especialista'), nullable=True)
    analista_id = db.Column(db.Integer, db.ForeignKey('especialistas.id_especialista'), nullable=True)
    estado = db.Column(db.String(20), nullable=False, default="pendiente")
    fecha_realizacion = db.Column(db.Date, nullable=True)
    psa = db.Column(db.Float, nullable=True)
    leucocitos = db.Column(db.Integer, nullable=True)
    hemoglobina = db.Column(db.Float, nullable=True)
    hematocrito = db.Column(db.Float, nullable=True)
    plaquetas = db.Column(db.Integer, nullable=True)
    creatinina = db.Column(db.Float, nullable=True)
    glucosa = db.Column(db.Float, nullable=True)
    colesterol = db.Column(db.Float, nullable=True)
    observaciones = db.Column(db.String(500), nullable=True)
