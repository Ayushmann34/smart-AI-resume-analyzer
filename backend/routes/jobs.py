"""
Job roles routes
"""

import json
from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from models import get_db

jobs_bp = Blueprint('jobs', __name__)

@jobs_bp.route('/roles', methods=['GET'])
@jwt_required()
def get_job_roles():
    db = get_db()
    roles = db.execute("SELECT * FROM job_roles ORDER BY title").fetchall()
    db.close()
    
    return jsonify({
        "roles": [{
            "id": r['id'],
            "title": r['title'],
            "category": r['category'],
            "required_skills": json.loads(r['required_skills']),
            "preferred_skills": json.loads(r['preferred_skills']),
            "description": r['description']
        } for r in roles]
    })
