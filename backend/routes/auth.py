"""
Authentication routes - JWT-based signup/login
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from models import get_db
from datetime import timedelta

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    name = data.get('name', '').strip()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')
    
    if not name or not email or not password:
        return jsonify({"error": "Name, email, and password are required"}), 400
    
    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters"}), 400
    
    db = get_db()
    existing = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
    if existing:
        db.close()
        return jsonify({"error": "Email already registered"}), 409
    
    password_hash = generate_password_hash(password)
    cursor = db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        (name, email, password_hash)
    )
    db.commit()
    user_id = cursor.lastrowid
    db.close()
    
    token = create_access_token(identity=str(user_id), expires_delta=timedelta(days=7))
    
    return jsonify({
        "message": "Account created successfully",
        "token": token,
        "user": {"id": user_id, "name": name, "email": email}
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')
    
    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400
    
    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    db.close()
    
    if not user or not check_password_hash(user['password_hash'], password):
        return jsonify({"error": "Invalid email or password"}), 401
    
    token = create_access_token(identity=str(user['id']), expires_delta=timedelta(days=7))
    
    return jsonify({
        "message": "Login successful",
        "token": token,
        "user": {
            "id": user['id'],
            "name": user['name'],
            "email": user['email'],
            "avatar_url": user['avatar_url']
        }
    })

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_profile():
    user_id = get_jwt_identity()
    db = get_db()
    user = db.execute("SELECT id, name, email, avatar_url, created_at FROM users WHERE id = ?", (user_id,)).fetchone()
    
    # Get stats
    resume_count = db.execute("SELECT COUNT(*) as c FROM resumes WHERE user_id = ?", (user_id,)).fetchone()['c']
    analysis_count = db.execute("SELECT COUNT(*) as c FROM analyses WHERE user_id = ?", (user_id,)).fetchone()['c']
    avg_score = db.execute("SELECT AVG(overall_score) as avg FROM analyses WHERE user_id = ?", (user_id,)).fetchone()['avg']
    db.close()
    
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    return jsonify({
        "user": {
            "id": user['id'],
            "name": user['name'],
            "email": user['email'],
            "avatar_url": user['avatar_url'],
            "created_at": user['created_at']
        },
        "stats": {
            "resumes_uploaded": resume_count,
            "analyses_completed": analysis_count,
            "average_score": round(avg_score, 1) if avg_score else 0
        }
    })

@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    user_id = get_jwt_identity()
    data = request.get_json()
    name = data.get('name', '').strip()
    
    if not name:
        return jsonify({"error": "Name is required"}), 400
    
    db = get_db()
    db.execute("UPDATE users SET name = ? WHERE id = ?", (name, user_id))
    db.commit()
    db.close()
    
    return jsonify({"message": "Profile updated successfully"})
