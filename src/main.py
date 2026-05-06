import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    # Configuración de la base de datos PostgreSQL
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Clave secreta para JWT (necesaria para el login)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    
    # Inicializar la base de datos con la app
    db.init_app(app)
    
    # Endpoint de prueba
    @app.route('/health', methods=['GET'])
    def health_check():
        return jsonify({
            "status": "ok", 
            "message": "API de la Clínica DIAS funcionando y conectada a PostgreSQL!"
        }), 200

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)