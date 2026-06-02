"""
Resume Analysis Service
"""
import re
from collections import Counter
from app.services.job_matching import JobMatchingService

class ResumeAnalysisService:
    """Service for analyzing resume content"""
    
    def __init__(self):
        """Initialize the analysis service"""
        self.job_service = JobMatchingService()
        self.common_skills = self._load_common_skills()
    
    def _load_common_skills(self):
        """Load common technical and soft skills"""
        return {
            'technical': [
                'Python', 'Java', 'JavaScript', 'C++', 'C#', 'Go', 'Rust', 'Ruby', 'PHP',
                'SQL', 'MongoDB', 'PostgreSQL', 'MySQL', 'Redis', 'Docker', 'Kubernetes',
                'AWS', 'Azure', 'GCP', 'React', 'Vue', 'Angular', 'Node.js', 'Django',
                'Flask', 'Spring', 'FastAPI', 'Git', 'Linux', 'Windows', 'MacOS',
                'HTML', 'CSS', 'REST API', 'GraphQL', 'Machine Learning', 'AI',
                'TensorFlow', 'PyTorch', 'Scikit-learn', 'Pandas', 'NumPy', 'Excel'
            ],
            'soft': [
                'Communication', 'Leadership', 'Teamwork', 'Problem Solving', 'Time Management',
                'Project Management', 'Critical Thinking', 'Adaptability', 'Creativity',
                'Attention to Detail', 'Organization', 'Collaboration'
            ]
        }
    
    def analyze_resume(self, resume):
        """
        Perform comprehensive resume analysis
        Returns analysis results with scores
        """
        analysis = {
            'overall_score': 0,
            'skills_score': 0,
            'experience_score': 0,
            'education_score': 0,
            'formatting_score': 0,
            'strengths': [],
            'improvements': [],
            'ats_score': 0,
            'keyword_suggestions': []
        }
        
        # Analyze different sections
        analysis['skills_score'] = self._analyze_skills(resume)
        analysis['experience_score'] = self._analyze_experience(resume)
        analysis['education_score'] = self._analyze_education(resume)
        analysis['formatting_score'] = self._analyze_formatting(resume)
        analysis['ats_score'] = self._analyze_ats_score(resume)
        
        # Calculate overall score
        analysis['overall_score'] = (
            analysis['skills_score'] * 0.25 +
            analysis['experience_score'] * 0.25 +
            analysis['education_score'] * 0.15 +
            analysis['formatting_score'] * 0.20 +
            analysis['ats_score'] * 0.15
        )
        
        # Generate strengths and improvements
        analysis['strengths'] = self._identify_strengths(resume, analysis)
        analysis['improvements'] = self._identify_improvements(resume, analysis)
        analysis['keyword_suggestions'] = self._suggest_keywords(resume)
        
        return analysis
    
    def _analyze_skills(self, resume):
        """Analyze skills section"""
        score = 0
        
        if not resume.skills:
            return 20  # Minimum score for having no skills listed
        
        score += min(len(resume.skills) * 5, 40)  # Up to 40 points for skill count
        
        # Check for technical skills
        technical_count = sum(
            1 for skill in resume.skills 
            if any(ts.lower() in skill.lower() for ts in self.common_skills['technical'])
        )
        score += min(technical_count * 3, 30)  # Up to 30 points
        
        # Check for soft skills
        soft_count = sum(
            1 for skill in resume.skills 
            if any(ss.lower() in skill.lower() for ss in self.common_skills['soft'])
        )
        score += min(soft_count * 2, 20)  # Up to 20 points
        
        # Bonus for variety
        if len(resume.skills) > 8:
            score += 10
        
        return min(score, 100)
    
    def _analyze_experience(self, resume):
        """Analyze experience section"""
        score = 0
        
        if not resume.experience:
            return 30  # Minimum for fresh graduates
        
        score += min(len(resume.experience) * 15, 50)  # Up to 50 points
        
        # Analyze experience descriptions
        total_words = sum(
            len(' '.join(exp.get('description', [])).split()) 
            for exp in resume.experience
        )
        score += min(total_words // 50, 30)  # Up to 30 points for description detail
        
        # Look for action verbs
        action_verbs = [
            'developed', 'designed', 'implemented', 'managed', 'led', 'created',
            'improved', 'optimized', 'deployed', 'built', 'architected'
        ]
        bullet_count = sum(
            1 for exp in resume.experience
            for desc in exp.get('description', [])
            if any(verb in desc.lower() for verb in action_verbs)
        )
        score += min(bullet_count * 5, 20)
        
        return min(score, 100)
    
    def _analyze_education(self, resume):
        """Analyze education section"""
        score = 0
        
        if not resume.education:
            return 30
        
        degree_keywords = ['bachelor', 'master', 'phd', 'diploma', 'certification']
        has_degree = any(
            any(deg in edu.lower() for deg in degree_keywords)
            for edu in resume.education
        )
        
        if has_degree:
            score += 60
        
        score += min(len(resume.education) * 15, 40)
        
        return min(score, 100)
    
    def _analyze_formatting(self, resume):
        """Analyze formatting and structure"""
        score = 50  # Base score
        
        # Check for contact information
        if resume.email:
            score += 10
        if resume.phone:
            score += 10
        if resume.location:
            score += 10
        
        # Check for summary/objective
        if resume.summary:
            score += 10
        
        # Check for well-organized sections
        sections_present = sum([
            bool(resume.skills),
            bool(resume.experience),
            bool(resume.education)
        ])
        score += min(sections_present * 10, 30)
        
        return min(score, 100)
    
    def _analyze_ats_score(self, resume):
        """Analyze ATS (Applicant Tracking System) compatibility"""
        score = 50  # Base score
        
        # Check for simple formatting
        raw_text = resume.raw_text or ""
        
        # Check for special characters that might break ATS
        special_chars = len(re.findall(r'[®™©]', raw_text))
        if special_chars == 0:
            score += 10
        
        # Check for proper line breaks
        lines = raw_text.split('\n')
        if len(lines) > 10:
            score += 10
        
        # Check for contact info (ATS looks for this)
        if resume.email and resume.phone:
            score += 10
        
        # Check for standard section headers
        headers = ['experience', 'education', 'skills', 'projects']
        found_headers = sum(
            1 for header in headers
            if header in raw_text.lower()
        )
        score += min(found_headers * 5, 15)
        
        return min(score, 100)
    
    def _identify_strengths(self, resume, analysis):
        """Identify resume strengths"""
        strengths = []
        
        if analysis['skills_score'] >= 70:
            strengths.append('Strong technical skills section with relevant technologies')
        
        if analysis['experience_score'] >= 70:
            strengths.append('Good professional experience with detailed descriptions')
        
        if analysis['education_score'] >= 70:
            strengths.append('Strong educational background')
        
        if analysis['formatting_score'] >= 80:
            strengths.append('Well-organized and professionally formatted resume')
        
        if analysis['ats_score'] >= 75:
            strengths.append('Good ATS compatibility for applicant tracking systems')
        
        if len(resume.skills) >= 10:
            strengths.append(f'Comprehensive skill set with {len(resume.skills)} skills listed')
        
        return strengths
    
    def _identify_improvements(self, resume, analysis):
        """Identify areas for improvement"""
        improvements = []
        
        if analysis['skills_score'] < 70:
            improvements.append('Add more technical skills to match job requirements')
        
        if not resume.summary:
            improvements.append('Add a professional summary or objective statement')
        
        if analysis['experience_score'] < 70:
            improvements.append('Expand experience descriptions with measurable achievements')
        
        if analysis['education_score'] < 50:
            improvements.append('Consider adding relevant certifications or courses')
        
        if analysis['formatting_score'] < 80:
            improvements.append('Improve formatting and organization for better readability')
        
        if analysis['ats_score'] < 75:
            improvements.append('Use standard formatting to improve ATS compatibility')
        
        # Check for action verbs
        if analysis['experience_score'] < 60:
            improvements.append('Use strong action verbs in experience descriptions (developed, designed, led)')
        
        return improvements
    
    def _suggest_keywords(self, resume):
        """Suggest important keywords to add"""
        suggestions = []
        
        # Get top skills from common list
        all_skills = self.common_skills['technical'] + self.common_skills['soft']
        resume_skills_lower = [s.lower() for s in (resume.skills or [])]
        
        for skill in all_skills:
            if skill.lower() not in resume_skills_lower:
                suggestions.append(skill)
        
        return suggestions[:10]  # Return top 10 suggestions
    
    def match_job_skills(self, resume, job_title):
        """
        Match resume skills with job requirements
        """
        return self.job_service.match_skills(resume.skills or [], job_title)
