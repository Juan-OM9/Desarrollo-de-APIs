# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from .config import DevelopmentConfig


# Crear la instancia de SQLAlchemy (el ORM)
# ORM = Object Relational Mapper: convierte tablas en clases Python
db = SQLAlchemy()


def create_app(config=DevelopmentConfig):
    """
    Patrón Application Factory: crea y configura la app Flask.
    Esto permite crear múltiples instancias con diferentes configuraciones.
    """
    app = Flask(__name__)
    
    # Cargar configuración
    app.config.from_object(config)
    
    # Inicializar extensiones con la app
    db.init_app(app)
    CORS(app)  # Permite peticiones desde otros dominios (ej. React)
    
    # Registrar rutas (blueprints)
    from .routes import main_bp
    app.register_blueprint(main_bp)
    
    return app

# Agregar en app/__init__.py
from flasgger import Swagger


def create_app(config=DevelopmentConfig):
    app = Flask(__name__)
    # ... configuración existente ...
    
    # Configurar Swagger
    swagger_config = {
        "headers": [],
        "specs": [{"endpoint": "apispec", "route": "/apispec.json"}],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs/"  # La documentación estará en /docs/
    }
    
    swagger_template = {
        "info": {
            "title": "API Escolar - ITIC",
            "version": "1.0.0",
            "description": "API REST para gestión escolar"
        },
        "securityDefinitions": {
            "Bearer": {
                "type": "apiKey",
                "name": "Authorization",
                "in": "header"
            }
        }
    }
    Swagger(app, config=swagger_config, template=swagger_template)
    
    return app

