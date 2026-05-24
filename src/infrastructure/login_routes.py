from flask import Blueprint, request, jsonify
from src.application.login_service import LoginService
from src.infrastructure.repositories import EspecialistaRepository

login_bp = Blueprint('login', __name__)

@login_bp.route('/api/login', methods=['POST'])
def login():
    """
    Endpoint para el CU01: Iniciar sesión.
    """
    datos = request.get_json()
    
    if not datos or 'username' not in datos or 'password' not in datos:
        return jsonify({"error": "Faltan credenciales (username o password)"}), 400
        
    username = datos['username']
    password_plana = datos['password']
    
    especialista_repo = EspecialistaRepository()

    login_service = LoginService(especialista_repo)
    
    # ejecucion del caso de uso 
    es_valido, resultado = login_service.checkCredentials(username, password_plana)
  
    if es_valido:
        return jsonify({"message": "Login exitoso", "token": resultado}), 200
    else:
        return jsonify({"error": resultado}), 401
