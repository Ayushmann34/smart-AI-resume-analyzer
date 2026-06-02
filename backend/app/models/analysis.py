"""
Analysis Model
"""
from app import db
from datetime import datetime
import uuid

class Analysis(db.Model):
    """Analysis model for storing resume analysis results"""
    __tablename__ = 'analyses'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    resume_id = db.Column(db.String(36), db.ForeignKey('resumes.id'), nullable=False)
    
    # Analysis scores
    overall_score = db.Column(db.Float, default=0.0)  # 0-100
    skills_score = db.Column(db.Float, default=0.0)
    experience_score = db.Column(db.Float, default=0.0)
    education_score = db.Column(db.Float, default=0.0)
    formatting_score = db.Column(db.Float, default=0.0)
    
    # Job matching
    job_title = db.Column(db.String(255))
    job_match_score = db.Column(db.Float, default=0.0)  # 0-100
    matching_skills = db.Column(db.JSON)  # List of matched skills
    missing_skills = db.Column(db.JSON)  # List of missing skills
    
    # Feedback
    strengths = db.Column(db.JSON)  # List of strengths
    improvements = db.Column(db.JSON)  # List of improvement suggestions
    ats_score = db.Column(db.Float)  # ATS optimization score
    keyword_suggestions = db.Column(db.JSON)  # Suggested keywords
    
    # AI Suggestions
    ai_suggestions = db.Column(db.JSON)  # AI-generated suggestions
    rewritten_bullets = db.Column(db.JSON)  # Rewritten bullet points
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert analysis to dictionary"""
        return {
            'id': self.id,
            'resume_id': self.resume_id,
            'overall_score': self.overall_score,
            'skills_score': self.skills_score,
            'experience_score': self.experience_score,
            'education_score': self.education_score,
            'formatting_score': self.formatting_score,
            'job_title': self.job_title,
            'job_match_score': self.job_match_score,
            'matching_skills': self.matching_skills or [],
            'missing_skills': self.missing_skills or [],
            'strengths': self.strengths or [],
            'improvements': self.improvements or [],
            'ats_score': self.ats_score,
            'keyword_suggestions': self.keyword_suggestions or [],
            'ai_suggestions': self.ai_suggestions or {},
            'rewritten_bullets': self.rewritten_bullets or [],
            'created_at': self.created_at.isoformat()
        }
