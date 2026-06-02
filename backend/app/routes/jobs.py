"""
Job Roles and Matching Routes
"""
from flask import Blueprint, request, jsonify
from app.services import JobMatchingService

job_bp = Blueprint('jobs', __name__)

# Initialize job matching service
job_service = JobMatchingService()

@job_bp.route('/titles', methods=['GET'])
def get_job_titles():
    """Get list of available job titles"""
    try:
        titles = job_service.get_available_job_titles()
        return jsonify({
            'count': len(titles),
            'job_titles': titles
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@job_bp.route('/skills/<job_title>', methods=['GET'])
def get_job_skills(job_title):
    """Get required skills for a job title"""
    try:
        skills = job_service.get_job_skills(job_title)
        if not skills:
            return jsonify({'error': 'Job title not found'}), 404
        
        return jsonify({
            'job_title': job_title,
            'required_skills': skills['required'],
            'preferred_skills': skills['preferred'],
            'total_skills': len(skills['required']) + len(skills['preferred'])
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@job_bp.route('/matching', methods=['POST'])
def match_skills():
    """
    Match skills between resume and job
    Expected JSON: {
        "user_skills": ["list", "of", "skills"],
        "job_title": "string"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'user_skills' not in data or 'job_title' not in data:
            return jsonify({'error': 'Missing required fields'}), 400
        
        user_skills = data['user_skills']
        job_title = data['job_title']
        
        matching_result = job_service.match_skills(user_skills, job_title)
        
        if not matching_result:
            return jsonify({'error': 'Job title not found'}), 404
        
        return jsonify({
            'job_title': job_title,
            'match_score': matching_result['match_score'],
            'matching_skills': matching_result['matching_skills'],
            'missing_skills': matching_result['missing_skills'],
            'additional_skills': matching_result['additional_skills'],
            'match_percentage': matching_result['match_percentage']
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@job_bp.route('/recommendations', methods=['POST'])
def get_recommendations():
    """
    Get learning recommendations for missing skills
    Expected JSON: {
        "missing_skills": ["list", "of", "skills"]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'missing_skills' not in data:
            return jsonify({'error': 'Missing required fields'}), 400
        
        missing_skills = data['missing_skills']
        
        recommendations = job_service.get_learning_paths(missing_skills)
        
        return jsonify({
            'recommendations': recommendations
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@job_bp.route('/search', methods=['POST'])
def search_jobs():
    """
    Search for job recommendations based on skills
    Expected JSON: {
        "user_skills": ["list", "of", "skills"]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'user_skills' not in data:
            return jsonify({'error': 'Missing user_skills'}), 400
        
        user_skills = data['user_skills']
        
        recommendations = job_service.find_matching_jobs(user_skills)
        
        return jsonify({
            'count': len(recommendations),
            'recommendations': recommendations
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
