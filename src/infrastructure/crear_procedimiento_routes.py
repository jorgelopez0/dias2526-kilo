# src/infrastructure/procedimiento_routes.py
from flask import Blueprint, request, jsonify, current_app
from src.application.crear_procedimiento_service import CrearProcedimientoService

procedimiento_blueprint = Blueprint('procedimiento', __name__)

@procedimiento_blueprint.route('/procedimientos', methods=['POST'])
def crear_procedimiento():
    datos = request.get_json()
    id_paciente = datos.get('id_paciente')
    urologo_id = datos.get('urologo_id')

    if not id_paciente or not urologo_id:
        return jsonify({"error": "Faltan parámetros obligatorios (id_paciente o urologo_id)"}), 400

    servicio = CrearProcedimientoService(
        paciente_repository=current_app.paciente_repo,
        procedimiento_repository=current_app.procedimiento_repo
    )

    exito, error_mensaje, nuevo_procedimiento = servicio.ejecutar(id_paciente, urologo_id)

    if not exito:
        return jsonify({"error": error_mensaje}), 409

    return jsonify({
        "mensaje": "Procedimiento clínico creado correctamente.",
        "id_procedimiento": nuevo_procedimiento.id_procedimiento,
        "estado": nuevo_procedimiento.estado
    }), 201