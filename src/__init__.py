from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Inicializar extensiones
db = SQLAlchemy()
migrate = Migrate()


def create_app(config_name='development'):
    """
    Fábrica de aplicaciones Flask
    
    Args:
        config_name: Nombre de la configuración a usar
        
    Returns:
        app: Instancia de la aplicación Flask
    """
    # Crear instancia de Flask
    app = Flask(__name__)
    
    # Cargar configuración
    from .config import config
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)
    
    # Inicializar extensiones con la app
    db.init_app(app)
    migrate.init_app(app, db)
    
    # # Registrar blueprints
    register_blueprints(app)
    
    # # Registrar comandos CLI personalizados
    # register_commands(app)
    
    # # Manejadores de errores
    # register_error_handlers(app)
    
    return app

def register_blueprints(app):
#     """Registrar blueprints de la aplicación"""
      from .controllers import main_bp
    
      app.register_blueprint(main_bp)



# def register_commands(app):
#     """Registrar comandos CLI personalizados"""
    
#     @app.cli.command()
#     def init_db():
#         """Inicializar la base de datos"""
#         db.create_all()
#         print('✓ Base de datos inicializada')
    
#     @app.cli.command()
#     def drop_db():
#         """Eliminar todas las tablas"""
#         if input('¿Estás seguro? (y/n): ').lower() == 'y':
#             db.drop_all()
#             print('✓ Base de datos eliminada')


# def register_error_handlers(app):
#     """Registrar manejadores de errores"""
    
#     @app.errorhandler(404)
#     def not_found_error(error):
#         return {'error': 'Recurso no encontrado'}, 404
    
#     @app.errorhandler(500)
#     def internal_error(error):
#         db.session.rollback()
#         return {'error': 'Error interno del servidor'}, 500