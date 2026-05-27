from flask import Blueprint, request, jsonify, g
from src.application.crear_procedimiento_service import CrearProcedimientoService
from src.infrastructure.repositories import PacienteRepository, ProcedimientoClinicoRepository, EspecialistaRepository
from src.infrastructure.security import requiere_token

procedimiento_bp = Blueprint('procedimiento', __name__)


@procedimiento_bp.route('/api/procedimientos', methods=['POST'])
@requiere_token
def crear_procedimiento():
    """
    Endpoint para el CU03: Crear procedimiento clínico.
    """
    datos = request.get_json()

    if not datos or 'id_paciente' not in datos:
        return jsonify({"error": "Falta el parámetro obligatorio id_paciente"}), 400

    id_paciente = datos.get('id_paciente')

    especialista_repo = EspecialistaRepository()
    especialista = especialista_repo.get_especialista(g.current_username)

    if not especialista:
        return jsonify({"error": "El especialista autenticado ya no existe en el sistema"}), 401

    servicio = CrearProcedimientoService(
        paciente_repository=PacienteRepository(),
        procedimiento_repository=ProcedimientoClinicoRepository()
    )

    exito, error_mensaje, nuevo_procedimiento = servicio.ejecutar(id_paciente, especialista.id_especialista)

    if not exito:
        return jsonify({"error": error_mensaje}), 409

    return jsonify({
        "mensaje": "Procedimiento clínico creado correctamente.",
        "id_procedimiento": nuevo_procedimiento.id_procedimiento,
        "estado": nuevo_procedimiento.estado
    }), 201
