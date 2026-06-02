"""
Smart AI Resume Analyzer - Flask Backend
Main application entry point
"""

from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

load_dotenv()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key')
    app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB
    
    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Initialize extensions
    CORS(app, origins=["http://localhost:5173", "http://localhost:3000"])
    JWTManager(app)
    
    # Initialize database
    from models import init_db
    init_db()
    
    # Register blueprints
    from routes.auth import auth_bp
    from routes.resume import resume_bp
    from routes.analysis import analysis_bp
    from routes.jobs import jobs_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(resume_bp, url_prefix='/api/resume')
    app.register_blueprint(analysis_bp, url_prefix='/api/analysis')
    app.register_blueprint(jobs_bp, url_prefix='/api/jobs')
    
    @app.route('/api/health')
    def health():
        return jsonify({"status": "ok", "message": "Smart AI Resume Analyzer API"})
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
