from flask import Blueprint, request, jsonify, g
from src.application.registrar_informe_service import RegistrarInformeService
from src.infrastructure.repositories import ProcedimientoClinicoRepository, InformeRepository, AnaliticaRepository, EspecialistaRepository
from src.infrastructure.security import requiere_token

registrar_informe_bp = Blueprint('registrar_informe', __name__)


@registrar_informe_bp.route('/api/procedimientos/<int:procedimiento_id>/informe', methods=['POST'])
@requiere_token
def registrar_informe(procedimiento_id):
    """
    Endpoint para el CU04: Registrar informe clínico inicial.
    """
    datos = request.get_json()

    campos_esperados = ['antecedentes', 'sintomas', 'exploracion']
    if not datos or not all(campo in datos and datos[campo] for campo in campos_esperados):
        return jsonify({"error": "Faltan datos obligatorios del informe"}), 400

    servicio = RegistrarInformeService(
        procedimiento_repository=ProcedimientoClinicoRepository(),
        informe_repository=InformeRepository(),
        analitica_repository=AnaliticaRepository(),
        especialista_repository=EspecialistaRepository()
    )

    exito, error_mensaje = servicio.ejecutar(
        procedimiento_id=procedimiento_id,
        username=g.current_username,
        antecedentes=datos['antecedentes'],
        sintomas=datos['sintomas'],
        exploracion=datos['exploracion']
    )

    if not exito:
        if "Acceso denegado" in error_mensaje:
            return jsonify({"error": error_mensaje}), 403
        if "no existe" in error_mensaje:
            return jsonify({"error": error_mensaje}), 404
        return jsonify({"error": error_mensaje}), 409

    return jsonify({"mensaje": "Informe registrado y analítica solicitada automáticamente con éxito."}), 201
