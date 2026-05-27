from flask import Blueprint, jsonify, g
from src.application.consulta_procedimiento_service import ConsultaProcedimientoService
from src.infrastructure.repositories import ProcedimientoClinicoRepository, EspecialistaRepository
from src.infrastructure.security import requiere_token

consulta_procedimiento_bp = Blueprint('consulta_procedimiento', __name__)


@consulta_procedimiento_bp.route('/api/procedimientos/<int:procedimiento_id>', methods=['GET'])
@requiere_token
def consultar_procedimiento(procedimiento_id):
    """
    Endpoint para el CU06: Consultar un procedimiento clínico.
    """
    procedimiento_repo = ProcedimientoClinicoRepository()
    especialista_repo = EspecialistaRepository()

    consulta_service = ConsultaProcedimientoService(procedimiento_repo, especialista_repo)

    es_valido, error, datos = consulta_service.get_procedure(procedimiento_id, g.current_username)

    if es_valido:
        return jsonify(datos), 200

    if error == "El procedimiento clínico no existe":
        return jsonify({"error": error}), 404
    if "Acceso denegado" in error:
        return jsonify({"error": error}), 403

    return jsonify({"error": error}), 400


@consulta_procedimiento_bp.route('/api/pacientes/<int:paciente_id>/procedimientos', methods=['GET'])
@requiere_token
def listar_procedimientos_paciente(paciente_id):
    """
    Endpoint auxiliar del CU06: Lista todos los procedimientos de un paciente.
    """
    procedimiento_repo = ProcedimientoClinicoRepository()
    especialista_repo = EspecialistaRepository()

    consulta_service = ConsultaProcedimientoService(procedimiento_repo, especialista_repo)

    es_valido, error, datos = consulta_service.get_procedures_by_patient(paciente_id, g.current_username)

    if es_valido:
        return jsonify({"procedimientos": datos}), 200

    if "Acceso denegado" in error:
        return jsonify({"error": error}), 403

    return jsonify({"error": error}), 400
