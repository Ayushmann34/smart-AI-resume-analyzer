"""
Analysis routes - resume scoring, feedback, AI suggestions
"""

import json
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import get_db
from ai_analyzer import calculate_scores, generate_feedback, get_ai_suggestions, match_job_skills, calculate_ats_score

analysis_bp = Blueprint('analysis', __name__)

@analysis_bp.route('/analyze/<int:resume_id>', methods=['POST'])
@jwt_required()
def analyze_resume(resume_id):
    user_id = get_jwt_identity()
    data = request.get_json() or {}
    job_role = data.get('job_role', '')
    
    db = get_db()
    resume = db.execute(
        "SELECT * FROM resumes WHERE id = ? AND user_id = ?",
        (resume_id, user_id)
    ).fetchone()
    
    if not resume:
        db.close()
        return jsonify({"error": "Resume not found"}), 404
    
    parsed_data = json.loads(resume['parsed_data']) if resume['parsed_data'] else {}
    
    # Calculate scores
    scores = calculate_scores(parsed_data)
    
    # Generate feedback
    feedback = generate_feedback(parsed_data, scores)
    
    # ATS score
    ats_score = calculate_ats_score(parsed_data)
    
    # Job matching
    job_match = {}
    if job_role:
        role = db.execute("SELECT * FROM job_roles WHERE title = ?", (job_role,)).fetchone()
        if role:
            required = json.loads(role['required_skills'])
            preferred = json.loads(role['preferred_skills'])
            job_match = match_job_skills(parsed_data.get('skills', []), required, preferred)
    
    # AI suggestions
    ai_suggestions = get_ai_suggestions(parsed_data, job_role)
    
    # Save analysis
    cursor = db.execute(
        """INSERT INTO analyses 
        (resume_id, user_id, overall_score, skills_score, experience_score, 
         education_score, projects_score, formatting_score, skills_found, 
         skills_missing, feedback, ai_suggestions, job_role, ats_score)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            resume_id, user_id, scores['overall'], scores['skills'],
            scores['experience'], scores['education'], scores['projects'],
            scores['formatting'],
            json.dumps(parsed_data.get('skills', [])),
            json.dumps(job_match.get('missing_required', []) + job_match.get('missing_preferred', [])),
            json.dumps(feedback),
            json.dumps(ai_suggestions),
            job_role, ats_score
        )
    )
    db.commit()
    analysis_id = cursor.lastrowid
    db.close()
    
    return jsonify({
        "analysis_id": analysis_id,
        "scores": scores,
        "ats_score": ats_score,
        "feedback": feedback,
        "job_match": job_match,
        "ai_suggestions": ai_suggestions,
        "skills_found": parsed_data.get('skills', []),
        "parsed": {
            "email": parsed_data.get("email", ""),
            "phone": parsed_data.get("phone", ""),
            "education": parsed_data.get("education", []),
            "experience_years": parsed_data.get("experience_years", 0),
            "sections": parsed_data.get("sections", {}),
            "word_count": parsed_data.get("word_count", 0),
        }
    })

@analysis_bp.route('/history', methods=['GET'])
@jwt_required()
def analysis_history():
    user_id = get_jwt_identity()
    db = get_db()
    analyses = db.execute(
        """SELECT a.id, a.overall_score, a.ats_score, a.job_role, a.analyzed_at,
                  r.filename
           FROM analyses a 
           JOIN resumes r ON a.resume_id = r.id 
           WHERE a.user_id = ? 
           ORDER BY a.analyzed_at DESC LIMIT 20""",
        (user_id,)
    ).fetchall()
    db.close()
    
    return jsonify({
        "analyses": [{
            "id": a['id'],
            "filename": a['filename'],
            "overall_score": a['overall_score'],
            "ats_score": a['ats_score'],
            "job_role": a['job_role'],
            "analyzed_at": a['analyzed_at']
        } for a in analyses]
    })

@analysis_bp.route('/<int:analysis_id>', methods=['GET'])
@jwt_required()
def get_analysis(analysis_id):
    user_id = get_jwt_identity()
    db = get_db()
    analysis = db.execute(
        """SELECT a.*, r.filename FROM analyses a 
           JOIN resumes r ON a.resume_id = r.id 
           WHERE a.id = ? AND a.user_id = ?""",
        (analysis_id, user_id)
    ).fetchone()
    db.close()
    
    if not analysis:
        return jsonify({"error": "Analysis not found"}), 404
    
    return jsonify({
        "id": analysis['id'],
        "filename": analysis['filename'],
        "scores": {
            "overall": analysis['overall_score'],
            "skills": analysis['skills_score'],
            "experience": analysis['experience_score'],
            "education": analysis['education_score'],
            "projects": analysis['projects_score'],
            "formatting": analysis['formatting_score'],
        },
        "ats_score": analysis['ats_score'],
        "job_role": analysis['job_role'],
        "skills_found": json.loads(analysis['skills_found']),
        "skills_missing": json.loads(analysis['skills_missing']),
        "feedback": json.loads(analysis['feedback']),
        "ai_suggestions": json.loads(analysis['ai_suggestions']),
        "analyzed_at": analysis['analyzed_at']
    })
