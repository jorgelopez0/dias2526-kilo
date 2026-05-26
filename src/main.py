import os
from flask import Flask, jsonify
from dotenv import load_dotenv

from src.infrastructure.alta_paciente_routes import alta_paciente_bp

from src.infrastructure.database import db
from src.infrastructure.orm_models import EspecialistaORM, PacienteORM, ProcedimientoClinicoORM

from src.infrastructure.login_routes import login_bp
from src.infrastructure.registro_paciente_routes import registro_paciente_bp

from src.infrastructure.crear_procedimiento_routes import procedimiento_bp
from src.infrastructure.consulta_procedimiento_routes import consulta_procedimiento_bp


# variables de entorno archivo .env
load_dotenv()

def create_app(test_config=False):
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'clave_por_defecto_por_si_falla_el_env')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    
    if test_config:
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    else:
        # configuracion de la base de datos
        app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
        
    # inicializar la base de datos centralizada
    db.init_app(app)
        
    # lee orm_models y crea las tablas en PostgreSQL
    with app.app_context():
        db.create_all()
        
    @app.route('/health', methods=['GET'])
    def health_check():
        return jsonify({
            "status": "ok", 
            "message": "API de la Clínica DIAS funcionando y conectada a PostgreSQL!"
        }), 200

    # registrar rutas
    app.register_blueprint(login_bp)
    app.register_blueprint(registro_paciente_bp)
    app.register_blueprint(alta_paciente_bp)
    app.register_blueprint(procedimiento_bp)
    app.register_blueprint(consulta_procedimiento_bp)


    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)