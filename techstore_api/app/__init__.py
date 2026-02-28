# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flasgger import Swagger
from .config import DevelopmentConfig

db = SQLAlchemy()
jwt = JWTManager()

def create_app(config=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config)

    db.init_app(app)
    jwt.init_app(app)
    CORS(app)

    swagger_config = {
        "headers": [],
        "specs": [{"endpoint": "apispec", "route": "/apispec.json"}],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs/"
    }
    swagger_template = {
        "info": {
            "title": "TechStore API",
            "version": "1.0.0",
            "description": "API REST completa para tienda de tecnología"
        },
        "securityDefinitions": {
            "Bearer": {
                "type": "apiKey",
                "name": "Authorization",
                "in": "header",
                "description": "Escribe: Bearer <tu_token>"
            }
        }
    }
    Swagger(app, config=swagger_config, template=swagger_template)

    from .routes import main_bp
    from .routes.auth import auth_bp
    from .routes.productos import productos_bp
    from .routes.clientes import clientes_bp
    from .routes.ordenes import ordenes_bp
    from .routes.reportes import reportes_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(productos_bp)
    app.register_blueprint(clientes_bp)
    app.register_blueprint(ordenes_bp)
    app.register_blueprint(reportes_bp)

    return app
