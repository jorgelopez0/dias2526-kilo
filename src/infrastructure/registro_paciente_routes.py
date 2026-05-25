from flask import Blueprint, request, jsonify, g
from datetime import datetime
from src.application.registro_paciente_service import RegistroPacienteService
from src.infrastructure.repositories import PacienteRepository, EspecialistaRepository
from src.infrastructure.security import requiere_token

registro_paciente_bp = Blueprint('registro_paciente', __name__)

@registro_paciente_bp.route('/api/pacientes', methods=['POST'])
@requiere_token
def registrar_paciente():
    """
    Endpoint para el CU02: Registrar paciente.
    """
    datos = request.get_json()
    
    campos_esperados = ['nombre', 'apellidos', 'dni', 'fecha_nacimiento', 'direccion', 'telefono']
    if not datos or not all(campo in datos for campo in campos_esperados):
        return jsonify({"error": "Faltan campos obligatorios en el formulario"}), 400
        
    try:
        fecha_nac = datetime.strptime(datos['fecha_nacimiento'], '%Y-%m-%d').date()
    except ValueError:
        return jsonify({"error": "Formato de fecha inválido. Usa YYYY-MM-DD"}), 400
        
    paciente_repo = PacienteRepository()
    especialista_repo = EspecialistaRepository()
    
    registro_service = RegistroPacienteService(paciente_repo, especialista_repo)
    
    # ejecutamos el caso de uso
    es_valido, campos_invalidos = registro_service.registerPac(
        nombre=datos['nombre'],
        apellidos=datos['apellidos'],
        dni=datos['dni'],
        fecha_nacimiento=fecha_nac,
        direccion=datos['direccion'],
        telefono=datos['telefono'],
        username_especialista=g.current_username
    )
    
    if es_valido:
        return jsonify({"message": "Paciente registrado con éxito"}), 201
    
    else:
        return jsonify({
            "error": "Los datos introducidos no son válidos",
            "campos_invalidos": campos_invalidos
        }), 400