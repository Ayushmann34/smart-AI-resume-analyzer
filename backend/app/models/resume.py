"""
Resume Model
"""
from app import db
from datetime import datetime
import uuid

class Resume(db.Model):
    """Resume model for storing parsed resume data"""
    __tablename__ = 'resumes'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_size = db.Column(db.Integer)  # in bytes
    file_type = db.Column(db.String(10))  # pdf, docx, txt
    
    # Extracted content
    raw_text = db.Column(db.Text)
    
    # Parsed sections
    full_name = db.Column(db.String(255))
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    location = db.Column(db.String(255))
    summary = db.Column(db.Text)
    
    # JSON-like storage for structured data
    skills = db.Column(db.JSON)  # List of skills
    experience = db.Column(db.JSON)  # List of job experiences
    education = db.Column(db.JSON)  # List of education details
    projects = db.Column(db.JSON)  # List of projects
    certifications = db.Column(db.JSON)  # List of certifications
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    
    # Relationships
    analyses = db.relationship('Analysis', backref='resume', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert resume to dictionary"""
        return {
            'id': self.id,
            'filename': self.filename,
            'file_type': self.file_type,
            'full_name': self.full_name,
            'email': self.email,
            'phone': self.phone,
            'location': self.location,
            'summary': self.summary,
            'skills': self.skills or [],
            'experience': self.experience or [],
            'education': self.education or [],
            'projects': self.projects or [],
            'certifications': self.certifications or [],
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
