from functools import wraps
from flask import request, jsonify, current_app, g
import jwt

def requiere_token(f):
    """
    Decorador para proteger rutas de Flask. 
    Verifica que la petición incluya un Token JWT válido en la cabecera Authorization.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # buscamos el token en la cabecera HTTP Authorization
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            if auth_header.startswith('Bearer '):
                token = auth_header.split(' ')[1]

        # si no hay token, denegamos el acceso
        if not token:
            return jsonify({"error": "Acceso denegado: Falta el token de autorización"}), 401

        # validamos que el token sea autentico y no haya caducado
        try:
            payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=["HS256"])
            g.current_username = payload['sub']
            
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "El token ha expirado. Por favor, inicia sesión de nuevo"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Token inválido o corrupto"}), 401

        # si todo es correcto, dejamos que la peticion continue hacia la ruta
        return f(*args, **kwargs)
    
    return decorated