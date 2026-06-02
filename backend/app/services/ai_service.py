"""
AI Service for Resume Suggestions
"""
import os
import json

class AIService:
    """Service for AI-powered resume suggestions"""
    
    def __init__(self):
        """Initialize AI service with API keys"""
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.gemini_key = os.getenv('GEMINI_API_KEY')
    
    def is_configured(self):
        """Check if AI service is configured"""
        return bool(self.openai_key or self.gemini_key)
    
    def get_suggestions(self, resume, analysis, job_title=None):
        """
        Get AI-powered suggestions for resume improvement
        """
        suggestions = {
            'summary_suggestions': self._suggest_summary(resume, job_title),
            'bullet_improvements': self._improve_bullet_points(resume),
            'keyword_recommendations': self._recommend_keywords(analysis, job_title),
            'overall_tips': self._get_improvement_tips(analysis)
        }
        
        return suggestions
    
    def _suggest_summary(self, resume, job_title=None):
        """Generate AI suggestions for professional summary"""
        # This would call OpenAI/Gemini API in production
        # For now, returning template-based suggestions
        
        summary_templates = {
            'Software Developer': f"Results-driven Software Developer with expertise in {', '.join(resume.skills[:3] if resume.skills else ['software development'])}. Proven track record of delivering high-quality solutions and collaborating with cross-functional teams.",
            'Data Scientist': f"Data-driven professional with strong expertise in {', '.join(resume.skills[:3] if resume.skills else ['data science, machine learning'])}. Demonstrated ability to derive actionable insights from complex datasets.",
            'Full Stack Developer': f"Versatile Full Stack Developer proficient in {', '.join(resume.skills[:3] if resume.skills else ['frontend and backend'])} technologies. Passionate about building scalable, user-centric applications.",
        }
        
        if job_title and job_title in summary_templates:
            return summary_templates[job_title]
        
        return f"Accomplished professional with {len(resume.experience or [])} years of experience and expertise in {', '.join(resume.skills[:3] if resume.skills else ['multiple technologies'])}."
    
    def _improve_bullet_points(self, resume):
        """Suggest improvements for bullet points in experience"""
        improvements = []
        
        if not resume.experience:
            return improvements
        
        for i, exp in enumerate(resume.experience[:3]):  # Top 3 experiences
            if 'description' in exp:
                for desc in exp.get('description', [])[:2]:  # Top 2 descriptions
                    improved = self._improve_single_bullet(desc, exp.get('title'))
                    if improved:
                        improvements.append({
                            'original': desc,
                            'improved': improved
                        })
        
        return improvements
    
    def _improve_single_bullet(self, bullet, job_title=None):
        """Improve a single bullet point"""
        # This would call AI in production
        # For now, using pattern matching
        
        action_verbs = {
            'worked': 'Developed',
            'helped': 'Contributed to',
            'did': 'Implemented',
            'made': 'Created',
            'fixed': 'Resolved',
            'created': 'Architected',
            'built': 'Engineered'
        }
        
        for old_verb, new_verb in action_verbs.items():
            if old_verb in bullet.lower():
                return bullet.replace(old_verb, new_verb)
        
        return None
    
    def _recommend_keywords(self, analysis, job_title=None):
        """Recommend keywords for ATS optimization"""
        keywords = []
        
        # Industry-specific keywords
        industry_keywords = {
            'tech': ['Agile', 'CI/CD', 'DevOps', 'Microservices', 'Cloud'],
            'finance': ['Financial Analysis', 'Risk Management', 'Compliance', 'Treasury'],
            'healthcare': ['HIPAA', 'EHR', 'Patient Care', 'Medical Records'],
            'marketing': ['SEO', 'SEM', 'Digital Marketing', 'Campaign Management', 'Analytics']
        }
        
        # Soft skills keywords
        soft_skills_keywords = [
            'Leadership',
            'Communication',
            'Problem Solving',
            'Team Player',
            'Time Management',
            'Critical Thinking'
        ]
        
        keywords.extend(soft_skills_keywords[:3])
        
        if analysis.get('ats_score', 0) < 70:
            keywords.extend(['Quantifiable Results', 'Performance Metrics'])
        
        return keywords
    
    def _get_improvement_tips(self, analysis):
        """Get general improvement tips based on analysis"""
        tips = []
        
        if analysis['skills_score'] < 60:
            tips.append({
                'tip': 'Enhance Technical Skills Section',
                'description': 'Add more relevant technical skills and certifications to match job market demands.',
                'priority': 'High'
            })
        
        if analysis['experience_score'] < 70:
            tips.append({
                'tip': 'Use Action-Oriented Language',
                'description': 'Start bullet points with strong action verbs (Developed, Designed, Led, etc.) and include measurable results.',
                'priority': 'High'
            })
        
        if analysis['ats_score'] < 75:
            tips.append({
                'tip': 'Optimize for ATS',
                'description': 'Use standard fonts, simple formatting, and include relevant keywords from job descriptions.',
                'priority': 'Medium'
            })
        
        if not analysis.get('strengths'):
            tips.append({
                'tip': 'Highlight Key Achievements',
                'description': 'Add specific quantifiable achievements and metrics to demonstrate impact.',
                'priority': 'Medium'
            })
        
        return tips


class PDFReportService:
    """Service for generating PDF reports of resume analysis"""
    
    def generate_report(self, resume, analysis, job_title=None):
        """
        Generate PDF report of resume analysis
        Returns PDF file path
        """
        # This would use reportlab or similar library
        # For now, returning a structure that can be used for report generation
        
        report_data = {
            'resume_name': resume.filename,
            'analysis_date': analysis.created_at.isoformat() if hasattr(analysis, 'created_at') else None,
            'scores': {
                'overall': analysis.get('overall_score', 0),
                'skills': analysis.get('skills_score', 0),
                'experience': analysis.get('experience_score', 0),
                'education': analysis.get('education_score', 0),
                'formatting': analysis.get('formatting_score', 0),
                'ats': analysis.get('ats_score', 0)
            },
            'job_match': {
                'job_title': job_title,
                'match_score': analysis.get('job_match_score', 0),
                'matching_skills': analysis.get('matching_skills', []),
                'missing_skills': analysis.get('missing_skills', [])
            },
            'strengths': analysis.get('strengths', []),
            'improvements': analysis.get('improvements', []),
            'recommendations': analysis.get('keyword_suggestions', [])
        }
        
        return report_data
