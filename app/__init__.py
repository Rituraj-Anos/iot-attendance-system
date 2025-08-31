from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)

    # === Configuration ===
    app.config['SECRET_KEY'] = 'my-very-secret-key-12345'
    app.config['JWT_SECRET_KEY'] = 'my-very-secret-key-12345'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # === Initialize Extensions ===
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)

    # === Register Blueprints ===
    from app.auth import auth_bp
    from app.routes import students_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(students_bp)

    return app
