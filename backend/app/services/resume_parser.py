"""
Resume Parser Service
"""
import PyPDF2
from docx import Document
import re
import os

class ResumeParserService:
    """Service for parsing resume files (PDF, DOCX, TXT)"""
    
    def __init__(self):
        """Initialize the parser"""
        self.email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        self.phone_pattern = r'[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}'
    
    def parse_resume(self, file_path):
        """
        Parse resume from file
        Supports: PDF, DOCX, TXT
        """
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext == '.pdf':
            text = self._extract_pdf_text(file_path)
        elif file_ext in ['.docx', '.doc']:
            text = self._extract_docx_text(file_path)
        elif file_ext == '.txt':
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read()
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        # Parse the extracted text
        parsed_data = self._parse_text(text)
        parsed_data['raw_text'] = text
        
        return parsed_data
    
    def _extract_pdf_text(self, file_path):
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
        return text
    
    def _extract_docx_text(self, file_path):
        """Extract text from DOCX file"""
        text = ""
        try:
            doc = Document(file_path)
            for para in doc.paragraphs:
                text += para.text + "\n"
        except Exception as e:
            raise Exception(f"Error reading DOCX: {str(e)}")
        return text
    
    def _parse_text(self, text):
        """Parse resume text to extract information"""
        data = {
            'full_name': self._extract_name(text),
            'email': self._extract_email(text),
            'phone': self._extract_phone(text),
            'location': self._extract_location(text),
            'summary': self._extract_summary(text),
            'skills': self._extract_skills(text),
            'experience': self._extract_experience(text),
            'education': self._extract_education(text),
            'projects': self._extract_projects(text),
            'certifications': self._extract_certifications(text)
        }
        return data
    
    def _extract_name(self, text):
        """Extract name from resume"""
        lines = text.split('\n')
        if lines:
            # Usually the first non-empty line
            for line in lines[:5]:
                if line.strip() and len(line.split()) >= 2:
                    return line.strip()
        return None
    
    def _extract_email(self, text):
        """Extract email from resume"""
        match = re.search(self.email_pattern, text)
        return match.group(0) if match else None
    
    def _extract_phone(self, text):
        """Extract phone number from resume"""
        match = re.search(self.phone_pattern, text)
        return match.group(0) if match else None
    
    def _extract_location(self, text):
        """Extract location from resume"""
        # Look for common location indicators
        location_keywords = ['location:', 'city:', 'address:', 'based in']
        lines = text.lower().split('\n')
        for i, line in enumerate(lines):
            for keyword in location_keywords:
                if keyword in line:
                    return line.replace(keyword, '').strip()
        return None
    
    def _extract_summary(self, text):
        """Extract professional summary"""
        summary_keywords = ['professional summary', 'about', 'objective', 'profile']
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in summary_keywords):
                # Get next few lines as summary
                summary_lines = []
                for j in range(i+1, min(i+5, len(lines))):
                    if lines[j].strip() and not any(
                        section in lines[j].lower() 
                        for section in ['experience', 'education', 'skills']
                    ):
                        summary_lines.append(lines[j].strip())
                    else:
                        break
                return ' '.join(summary_lines) if summary_lines else None
        return None
    
    def _extract_skills(self, text):
        """Extract skills from resume"""
        skills = []
        skills_keywords = ['skills', 'technical skills', 'competencies']
        lines = text.split('\n')
        
        capturing = False
        for line in lines:
            if any(keyword in line.lower() for keyword in skills_keywords):
                capturing = True
                continue
            
            if capturing:
                if any(section in line.lower() for section in ['experience', 'education', 'projects']):
                    break
                
                if line.strip():
                    # Split by common delimiters
                    skill_items = re.split(r'[,•\-|]', line)
                    for item in skill_items:
                        item = item.strip()
                        if item and len(item) > 2:
                            skills.append(item)
        
        return list(set(skills))[:20]  # Return unique, max 20 skills
    
    def _extract_experience(self, text):
        """Extract work experience"""
        experience = []
        exp_keywords = ['experience', 'work history', 'employment']
        lines = text.split('\n')
        
        capturing = False
        current_exp = {}
        
        for line in lines:
            if any(keyword in line.lower() for keyword in exp_keywords):
                capturing = True
                continue
            
            if capturing:
                if any(section in line.lower() for section in ['education', 'skills', 'projects']):
                    if current_exp:
                        experience.append(current_exp)
                    break
                
                # Look for job titles and companies
                if line.strip() and not line.startswith(' ') and not line.startswith('\t'):
                    if current_exp:
                        experience.append(current_exp)
                    current_exp = {'title': line.strip()}
                elif line.strip():
                    if 'description' not in current_exp:
                        current_exp['description'] = []
                    current_exp['description'].append(line.strip())
        
        return experience[:10]  # Return max 10 experiences
    
    def _extract_education(self, text):
        """Extract education details"""
        education = []
        edu_keywords = ['education', 'academic', 'degree', 'university', 'school']
        lines = text.split('\n')
        
        capturing = False
        for line in lines:
            if any(keyword in line.lower() for keyword in edu_keywords):
                capturing = True
                continue
            
            if capturing:
                if any(section in line.lower() for section in ['experience', 'skills', 'projects']):
                    break
                
                if line.strip():
                    education.append(line.strip())
        
        return education[:10]
    
    def _extract_projects(self, text):
        """Extract projects"""
        projects = []
        proj_keywords = ['projects', 'portfolio', 'achievements']
        lines = text.split('\n')
        
        capturing = False
        for line in lines:
            if any(keyword in line.lower() for keyword in proj_keywords):
                capturing = True
                continue
            
            if capturing:
                if any(section in line.lower() for section in ['experience', 'education', 'skills']):
                    break
                
                if line.strip():
                    projects.append(line.strip())
        
        return projects[:10]
    
    def _extract_certifications(self, text):
        """Extract certifications"""
        certifications = []
        cert_keywords = ['certification', 'certifications', 'license', 'credentials']
        lines = text.split('\n')
        
        capturing = False
        for line in lines:
            if any(keyword in line.lower() for keyword in cert_keywords):
                capturing = True
                continue
            
            if capturing:
                if any(section in line.lower() for section in ['experience', 'education', 'projects']):
                    break
                
                if line.strip():
                    certifications.append(line.strip())
        
        return certifications[:10]
