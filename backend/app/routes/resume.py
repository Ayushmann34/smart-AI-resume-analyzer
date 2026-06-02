"""
Resume Routes
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename
from app import db
from app.models import Resume, User
from app.services import ResumeParserService
import os
from datetime import datetime

resume_bp = Blueprint('resume', __name__)

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt'}
UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'uploads')
MAX_FILE_SIZE = int(os.getenv('MAX_UPLOAD_SIZE', 16777216))

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@resume_bp.route('/upload', methods=['POST'])
@jwt_required()
def upload_resume():
    """
    Upload a resume file
    Expected: multipart/form-data with 'file' field
    """
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed. Allowed: pdf, docx, doc, txt'}), 400
        
        # Check file size
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        file.seek(0)
        
        if file_size > MAX_FILE_SIZE:
            return jsonify({'error': f'File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.0f}MB'}), 413
        
        # Create upload folder if it doesn't exist
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S_')
        filename = timestamp + filename
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)
        
        # Parse resume
        try:
            parser = ResumeParserService()
            parsed_data = parser.parse_resume(file_path)
        except Exception as e:
            os.remove(file_path)
            return jsonify({'error': f'Failed to parse resume: {str(e)}'}), 400
        
        # Create resume record
        resume = Resume(
            user_id=user_id,
            filename=file.filename,
            file_path=file_path,
            file_size=file_size,
            file_type=file.filename.rsplit('.', 1)[1].lower(),
            raw_text=parsed_data.get('raw_text', ''),
            full_name=parsed_data.get('full_name'),
            email=parsed_data.get('email'),
            phone=parsed_data.get('phone'),
            location=parsed_data.get('location'),
            summary=parsed_data.get('summary'),
            skills=parsed_data.get('skills', []),
            experience=parsed_data.get('experience', []),
            education=parsed_data.get('education', []),
            projects=parsed_data.get('projects', []),
            certifications=parsed_data.get('certifications', [])
        )
        
        db.session.add(resume)
        db.session.commit()
        
        return jsonify({
            'message': 'Resume uploaded successfully',
            'resume': resume.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@resume_bp.route('/list', methods=['GET'])
@jwt_required()
def list_resumes():
    """Get all resumes for the current user"""
    try:
        user_id = get_jwt_identity()
        resumes = Resume.query.filter_by(user_id=user_id, is_archived=False).order_by(Resume.created_at.desc()).all()
        
        return jsonify({
            'count': len(resumes),
            'resumes': [r.to_dict() for r in resumes]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@resume_bp.route('/<resume_id>', methods=['GET'])
@jwt_required()
def get_resume(resume_id):
    """Get specific resume details"""
    try:
        user_id = get_jwt_identity()
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        return jsonify(resume.to_dict()), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@resume_bp.route('/<resume_id>', methods=['DELETE'])
@jwt_required()
def delete_resume(resume_id):
    """Delete a resume"""
    try:
        user_id = get_jwt_identity()
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        # Delete file
        if os.path.exists(resume.file_path):
            os.remove(resume.file_path)
        
        # Delete from database
        db.session.delete(resume)
        db.session.commit()
        
        return jsonify({'message': 'Resume deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@resume_bp.route('/<resume_id>/archive', methods=['PUT'])
@jwt_required()
def archive_resume(resume_id):
    """Archive a resume"""
    try:
        user_id = get_jwt_identity()
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        resume.is_archived = True
        db.session.commit()
        
        return jsonify({'message': 'Resume archived successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
