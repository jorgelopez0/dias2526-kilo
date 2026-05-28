
from flask import Blueprint, request, jsonify, current_app
# Importamos el decorador que han creado tus compañeros para validar el JWT
from src.infrastructure.security import requiere_token 
from src.application.registrar_informe_service import RegistrarInformeService

registrar_informe_blueprint = Blueprint('registrar_informe', __name__)

@registrar_informe_blueprint.route('/procedimientos/<int:procedimiento_id>/informe', methods=['POST'])
@requiere_token  # Protegemos el endpoint: solo especialistas con JWT válido pueden pasar
def registrar_informe(usuario_actual, procedimiento_id):
    """
    Endpoint para el CU04.
    El parámetro 'usuario_actual' lo inyecta automáticamente el decorador @requiere_token.
    """
    datos = request.get_json()
    antecedentes = datos.get('antecedentes')
    sintomas = datos.get('sintomas')
    exploracion = datos.get('exploracion')

    if not antecedentes or not sintomas or not exploracion:
        return jsonify({"error": "Faltan datos obligatorios del informe"}), 400

    # Asumimos que el payload del token devuelve el ID del especialista autenticado
    urologo_id = usuario_actual.get('id') #'id_especialista'

    # Instanciamos el servicio con los repositorios
    servicio = RegistrarInformeService(
        procedimiento_repository=current_app.procedimiento_repo,
        informe_repository=current_app.informe_repo,
        analitica_repository=current_app.analitica_repo
    )

    exito, error_mensaje = servicio.ejecutar(
        procedimiento_id=procedimiento_id,
        urologo_id=urologo_id,
        antecedentes=antecedentes,
        sintomas=sintomas,
        exploracion=exploracion
    )

    if not exito:
        return jsonify({"error": error_mensaje}), 409

    return jsonify({
        "mensaje": "Informe registrado y analítica solicitada automáticamente con éxito."
    }), 201