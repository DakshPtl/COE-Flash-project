from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    # Basic Config
    app.config["SECRET_KEY"] = "dev-secret-key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///course_portal.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    
    # Init DB
    db.init_app(app)
    
    # Import Blueprints
    from app.main.routes import main_bp
    from app.courses.routes import courses_bp
    from app.admin.routes import admin_bp
    
    # Register Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(courses_bp, url_prefix="/courses")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    
    return app