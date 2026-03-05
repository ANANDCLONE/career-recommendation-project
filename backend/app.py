"""
CareerPath Pro - Flask Backend
Main application entry point
"""

from flask import Flask, request, send_from_directory
from flask_cors import CORS
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
from db import close_db
import os
import json
import time

load_dotenv()

# Paths
BACKEND_DIR = os.path.dirname(__file__)
FRONTEND_DIR = os.path.join(BACKEND_DIR, '..', 'frontend')

# Initialize extensions
bcrypt = Bcrypt()
jwt = JWTManager()

def create_app():
    app = Flask(
        __name__,
        static_folder=os.path.abspath(FRONTEND_DIR),
        static_url_path=''
    )

    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev_secret')
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt_dev_secret')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = False  # Tokens don't expire for dev

    # Init extensions
    CORS(app, origins=['*'], supports_credentials=True)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # Register blueprints
    from routes.auth import auth_bp
    from routes.questions import questions_bp
    from routes.recommendations import recommendations_bp
    from routes.careers import careers_bp
    from routes.skills import skills_bp

    app.register_blueprint(auth_bp, url_prefix='/api')
    app.register_blueprint(questions_bp, url_prefix='/api')
    app.register_blueprint(recommendations_bp, url_prefix='/api')
    app.register_blueprint(careers_bp, url_prefix='/api')
    app.register_blueprint(skills_bp, url_prefix='/api')

    # Auto-close the per-request DB connection after every request
    app.teardown_appcontext(close_db)

    # ── Serve Frontend ──────────────────────────────────────
    @app.route('/')
    def serve_index():
        return send_from_directory(app.static_folder, 'index.html')

    @app.route('/<path:path>')
    def serve_static(path):
        """Serve any frontend file (HTML, CSS, JS) by path."""
        full_path = os.path.join(app.static_folder, path)
        if os.path.isfile(full_path):
            return send_from_directory(app.static_folder, path)
        # Fallback to index.html for client-side routing
        return send_from_directory(app.static_folder, 'index.html')

    @app.route('/api/health')
    def health():
        return {'status': 'CareerPath Pro API is running 🚀', 'version': '1.0.0'}

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
