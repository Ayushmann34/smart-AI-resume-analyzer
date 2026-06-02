"""
Resume upload and management routes
"""

import os
import json
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename
from models import get_db
from resume_parser import parse_resume

resume_bp = Blueprint('resume', __name__)

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@resume_bp.route('/upload', methods=['POST'])
@jwt_required()
def upload_resume():
    user_id = get_jwt_identity()
    
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not allowed_file(file.filename):
        return jsonify({"error": "Unsupported file format. Use PDF or DOCX"}), 400
    
    filename = secure_filename(file.filename)
    # Add user_id prefix to avoid conflicts
    unique_filename = f"{user_id}_{filename}"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
    file.save(filepath)
    
    # Parse the resume
    parsed_data = parse_resume(filepath)
    
    if "error" in parsed_data:
        return jsonify({"error": parsed_data["error"]}), 500
    
    # Store in database
    db = get_db()
    cursor = db.execute(
        "INSERT INTO resumes (user_id, filename, filepath, raw_text, parsed_data) VALUES (?, ?, ?, ?, ?)",
        (user_id, filename, filepath, parsed_data.get("raw_text", ""), json.dumps(parsed_data))
    )
    db.commit()
    resume_id = cursor.lastrowid
    db.close()
    
    return jsonify({
        "message": "Resume uploaded and parsed successfully",
        "resume_id": resume_id,
        "filename": filename,
        "parsed": {
            "skills_count": len(parsed_data.get("skills", [])),
            "skills": parsed_data.get("skills", []),
            "education": parsed_data.get("education", []),
            "experience_years": parsed_data.get("experience_years", 0),
            "sections": parsed_data.get("sections", {}),
            "word_count": parsed_data.get("word_count", 0),
            "email": parsed_data.get("email", ""),
            "phone": parsed_data.get("phone", ""),
        }
    }), 201

@resume_bp.route('/list', methods=['GET'])
@jwt_required()
def list_resumes():
    user_id = get_jwt_identity()
    db = get_db()
    resumes = db.execute(
        "SELECT id, filename, uploaded_at FROM resumes WHERE user_id = ? ORDER BY uploaded_at DESC",
        (user_id,)
    ).fetchall()
    db.close()
    
    return jsonify({
        "resumes": [{"id": r['id'], "filename": r['filename'], "uploaded_at": r['uploaded_at']} for r in resumes]
    })

@resume_bp.route('/<int:resume_id>', methods=['GET'])
@jwt_required()
def get_resume(resume_id):
    user_id = get_jwt_identity()
    db = get_db()
    resume = db.execute(
        "SELECT * FROM resumes WHERE id = ? AND user_id = ?",
        (resume_id, user_id)
    ).fetchone()
    db.close()
    
    if not resume:
        return jsonify({"error": "Resume not found"}), 404
    
    parsed = json.loads(resume['parsed_data']) if resume['parsed_data'] else {}
    
    return jsonify({
        "id": resume['id'],
        "filename": resume['filename'],
        "uploaded_at": resume['uploaded_at'],
        "parsed": parsed
    })

@resume_bp.route('/<int:resume_id>', methods=['DELETE'])
@jwt_required()
def delete_resume(resume_id):
    user_id = get_jwt_identity()
    db = get_db()
    resume = db.execute("SELECT filepath FROM resumes WHERE id = ? AND user_id = ?", (resume_id, user_id)).fetchone()
    
    if not resume:
        db.close()
        return jsonify({"error": "Resume not found"}), 404
    
    # Delete file
    if os.path.exists(resume['filepath']):
        os.remove(resume['filepath'])
    
    # Delete from db
    db.execute("DELETE FROM analyses WHERE resume_id = ?", (resume_id,))
    db.execute("DELETE FROM resumes WHERE id = ?", (resume_id,))
    db.commit()
    db.close()
    
    return jsonify({"message": "Resume deleted successfully"})
