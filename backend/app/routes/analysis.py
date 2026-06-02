"""
Resume Analysis Routes
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Analysis, Resume, User
from app.services import ResumeAnalysisService, AIService

analysis_bp = Blueprint('analysis', __name__)

@analysis_bp.route('/analyze', methods=['POST'])
@jwt_required()
def analyze_resume():
    """
    Analyze a resume
    Expected JSON: {
        "resume_id": "string",
        "job_title": "string" (optional)
    }
    """
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        if not data or 'resume_id' not in data:
            return jsonify({'error': 'Missing resume_id'}), 400
        
        resume = Resume.query.filter_by(id=data['resume_id'], user_id=user_id).first()
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        # Create analysis service
        analysis_service = ResumeAnalysisService()
        
        # Analyze resume
        analysis_result = analysis_service.analyze_resume(resume)
        
        # Job matching if job_title provided
        job_title = data.get('job_title')
        if job_title:
            job_match = analysis_service.match_job_skills(resume, job_title)
            analysis_result['job_title'] = job_title
            analysis_result['job_match_score'] = job_match['match_score']
            analysis_result['matching_skills'] = job_match['matching_skills']
            analysis_result['missing_skills'] = job_match['missing_skills']
        
        # Get AI suggestions if API key is available
        ai_service = AIService()
        if ai_service.is_configured():
            try:
                ai_suggestions = ai_service.get_suggestions(
                    resume=resume,
                    analysis=analysis_result,
                    job_title=job_title
                )
                analysis_result['ai_suggestions'] = ai_suggestions
            except Exception as e:
                print(f"AI suggestion error: {e}")
        
        # Save analysis
        analysis = Analysis(
            user_id=user_id,
            resume_id=resume.id,
            overall_score=analysis_result['overall_score'],
            skills_score=analysis_result['skills_score'],
            experience_score=analysis_result['experience_score'],
            education_score=analysis_result['education_score'],
            formatting_score=analysis_result['formatting_score'],
            job_title=analysis_result.get('job_title'),
            job_match_score=analysis_result.get('job_match_score', 0),
            matching_skills=analysis_result.get('matching_skills', []),
            missing_skills=analysis_result.get('missing_skills', []),
            strengths=analysis_result.get('strengths', []),
            improvements=analysis_result.get('improvements', []),
            ats_score=analysis_result.get('ats_score', 0),
            keyword_suggestions=analysis_result.get('keyword_suggestions', []),
            ai_suggestions=analysis_result.get('ai_suggestions', {})
        )
        
        db.session.add(analysis)
        db.session.commit()
        
        return jsonify({
            'message': 'Analysis completed successfully',
            'analysis': analysis.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/list', methods=['GET'])
@jwt_required()
def list_analyses():
    """Get all analyses for current user"""
    try:
        user_id = get_jwt_identity()
        analyses = Analysis.query.filter_by(user_id=user_id).order_by(Analysis.created_at.desc()).all()
        
        return jsonify({
            'count': len(analyses),
            'analyses': [a.to_dict() for a in analyses]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/<analysis_id>', methods=['GET'])
@jwt_required()
def get_analysis(analysis_id):
    """Get specific analysis details"""
    try:
        user_id = get_jwt_identity()
        analysis = Analysis.query.filter_by(id=analysis_id, user_id=user_id).first()
        
        if not analysis:
            return jsonify({'error': 'Analysis not found'}), 404
        
        return jsonify(analysis.to_dict()), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/resume/<resume_id>', methods=['GET'])
@jwt_required()
def get_resume_analyses(resume_id):
    """Get all analyses for a specific resume"""
    try:
        user_id = get_jwt_identity()
        
        # Verify user owns the resume
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        analyses = Analysis.query.filter_by(resume_id=resume_id).order_by(Analysis.created_at.desc()).all()
        
        return jsonify({
            'count': len(analyses),
            'analyses': [a.to_dict() for a in analyses]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
