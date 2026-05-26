from flask import Blueprint, jsonify, g
from src.application.alta_paciente_service import AltaPacienteService
from src.infrastructure.repositories import (
    ProcedimientoClinicoRepository,
    EspecialistaRepository,
)
from src.infrastructure.security import requiere_token

alta_paciente_bp = Blueprint('alta_paciente', __name__)


@alta_paciente_bp.route('/api/procedimientos/<int:procedimiento_id>/alta', methods=['PATCH'])
@requiere_token
def dar_de_alta(procedimiento_id):
    """
    Endpoint para el CU07: Dar de alta al paciente.
    """
    procedimiento_repo = ProcedimientoClinicoRepository()
    especialista_repo = EspecialistaRepository()

    alta_service = AltaPacienteService(procedimiento_repo, especialista_repo)

    es_valido, error = alta_service.dischargePatient(procedimiento_id, g.current_username)

    if es_valido:
        return jsonify({"message": "Paciente dado de alta con éxito"}), 200

    if error == "El procedimiento clínico no existe":
        return jsonify({"error": error}), 404
    if "Acceso denegado" in error:
        return jsonify({"error": error}), 403

    return jsonify({"error": error}), 400
