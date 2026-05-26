from flask import Blueprint, request, jsonify, g
from datetime import datetime
from src.application.registro_analitica_service import RegistroAnaliticaService
from src.infrastructure.repositories import AnaliticaRepository, EspecialistaRepository
from src.infrastructure.security import requiere_token

registro_analitica_bp = Blueprint('registro_analitica', __name__)


@registro_analitica_bp.route('/api/analiticas/pendientes', methods=['GET'])
@requiere_token
def listar_analiticas_pendientes():
    """
    Endpoint para la primera parte del CU05: listar analíticas pendientes.
    """
    analitica_repo = AnaliticaRepository()
    especialista_repo = EspecialistaRepository()

    analitica_service = RegistroAnaliticaService(analitica_repo, especialista_repo)

    es_valido, error, datos = analitica_service.get_pendientes(g.current_username)

    if es_valido:
        return jsonify({"analiticas": datos}), 200

    if "Acceso denegado" in error:
        return jsonify({"error": error}), 403

    return jsonify({"error": error}), 400


@registro_analitica_bp.route('/api/analiticas/<int:analitica_id>/resultados', methods=['POST'])
@requiere_token
def registrar_resultados(analitica_id):
    """
    Endpoint para la segunda parte del CU05: registrar resultados de una analítica.
    """
    datos = request.get_json()

    campos_esperados = ['fecha_realizacion', 'psa', 'leucocitos', 'hemoglobina',
                        'hematocrito', 'plaquetas', 'creatinina', 'glucosa', 'colesterol']
    if not datos or not all(campo in datos for campo in campos_esperados):
        return jsonify({"error": "Faltan campos obligatorios en el formulario"}), 400

    try:
        fecha_realizacion = datetime.strptime(datos['fecha_realizacion'], '%Y-%m-%d').date()
    except ValueError:
        return jsonify({"error": "Formato de fecha inválido. Usa YYYY-MM-DD"}), 400

    analitica_repo = AnaliticaRepository()
    especialista_repo = EspecialistaRepository()

    analitica_service = RegistroAnaliticaService(analitica_repo, especialista_repo)

    es_valido, error, campos_invalidos = analitica_service.registrar_resultados(
        analitica_id=analitica_id,
        fecha_realizacion=fecha_realizacion,
        psa=float(datos['psa']),
        leucocitos=int(datos['leucocitos']),
        hemoglobina=float(datos['hemoglobina']),
        hematocrito=float(datos['hematocrito']),
        plaquetas=int(datos['plaquetas']),
        creatinina=float(datos['creatinina']),
        glucosa=float(datos['glucosa']),
        colesterol=float(datos['colesterol']),
        observaciones=datos.get('observaciones', ''),
        username=g.current_username
    )

    if es_valido:
        return jsonify({"message": "Resultados de analítica registrados con éxito"}), 200

    if error == "La analítica no existe":
        return jsonify({"error": error}), 404
    if "Acceso denegado" in error:
        return jsonify({"error": error}), 403
    if campos_invalidos:
        return jsonify({"error": error, "campos_invalidos": campos_invalidos}), 400

    return jsonify({"error": error}), 409
