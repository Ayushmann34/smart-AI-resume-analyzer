"""
Resume parsing utilities using pdfminer, pypdf, and docx
"""

import os
import re
import json
from io import BytesIO

def extract_text_from_pdf(file_path):
    """Extract text from PDF using pdfminer"""
    try:
        from pdfminer.high_level import extract_text
        text = extract_text(file_path)
        return text.strip()
    except Exception:
        try:
            from pypdf import PdfReader
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text.strip()
        except Exception as e:
            return f"Error extracting PDF text: {str(e)}"

def extract_text_from_docx(file_path):
    """Extract text from DOCX files"""
    try:
        import docx2txt
        text = docx2txt.process(file_path)
        return text.strip()
    except Exception as e:
        return f"Error extracting DOCX text: {str(e)}"

def extract_text(file_path):
    """Extract text from resume file (PDF or DOCX)"""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
    elif ext in ['.docx', '.doc']:
        return extract_text_from_docx(file_path)
    else:
        return "Unsupported file format"

def extract_email(text):
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    matches = re.findall(pattern, text)
    return matches[0] if matches else ""

def extract_phone(text):
    pattern = r'[\+]?[(]?[0-9]{1,4}[)]?[-\s\./0-9]{7,15}'
    matches = re.findall(pattern, text)
    return matches[0].strip() if matches else ""

def extract_links(text):
    pattern = r'https?://[^\s<>\"\')\]]+|www\.[^\s<>\"\')\]]+'
    return re.findall(pattern, text)

# Common skills database for matching
SKILLS_DB = [
    "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "C", "Go", "Rust", "Ruby",
    "PHP", "Swift", "Kotlin", "Scala", "R", "MATLAB", "Perl", "Shell", "Bash",
    "HTML", "CSS", "SASS", "LESS", "Tailwind CSS", "Bootstrap",
    "React", "Angular", "Vue.js", "Next.js", "Svelte", "jQuery",
    "Node.js", "Express", "Django", "Flask", "FastAPI", "Spring Boot", "Rails",
    "SQL", "MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch", "Cassandra",
    "SQLite", "Oracle", "DynamoDB", "Firebase",
    "AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform", "Ansible",
    "Jenkins", "GitHub Actions", "CI/CD", "GitLab CI",
    "Git", "GitHub", "GitLab", "Bitbucket",
    "REST API", "GraphQL", "gRPC", "WebSocket",
    "Machine Learning", "Deep Learning", "NLP", "Computer Vision",
    "TensorFlow", "PyTorch", "Scikit-learn", "Keras", "OpenCV",
    "Pandas", "NumPy", "Matplotlib", "Seaborn", "Plotly",
    "Data Structures", "Algorithms", "OOP", "Design Patterns",
    "Agile", "Scrum", "Kanban", "Jira", "Confluence",
    "Figma", "Adobe XD", "Sketch", "Photoshop", "Illustrator",
    "Linux", "Windows", "macOS", "Networking",
    "Microservices", "Serverless", "Message Queues", "RabbitMQ", "Kafka",
    "Testing", "Unit Testing", "Jest", "Pytest", "Selenium", "Cypress",
    "Security", "OWASP", "Penetration Testing", "Encryption",
    "Tableau", "Power BI", "Looker", "Data Visualization",
    "Excel", "Word", "PowerPoint", "Google Analytics",
    "Project Planning", "Risk Management", "Budgeting", "Leadership",
    "Communication", "Problem Solving", "Teamwork", "Critical Thinking",
    "Statistics", "Mathematics", "Data Analysis", "ETL", "Data Cleaning",
    "A/B Testing", "User Research", "Wireframing", "Prototyping",
    "Responsive Design", "Accessibility", "Performance Optimization",
    "SIEM", "Incident Response", "Vulnerability Assessment", "Firewalls",
    "Cloud Security", "Compliance", "GDPR",
    "Model Deployment", "MLOps", "Feature Engineering",
    "Spark", "Hadoop", "BigQuery", "Snowflake", "Airflow",
    "OAuth", "JWT", "Authentication", "Authorization",
    "Webpack", "Vite", "Babel", "ESLint", "Prettier",
    "Three.js", "D3.js", "Chart.js", "WebGL",
    "React Native", "Flutter", "Ionic", "Xamarin",
    "Blockchain", "Smart Contracts", "Solidity", "Web3",
    "AR/VR", "Unity", "Unreal Engine",
    "Natural Language Processing", "Transformers", "BERT", "GPT",
    "Database Design", "Server Management", "Cost Optimization",
    "Information Architecture", "Typography", "Color Theory", "Usability Testing",
    "Stakeholder Management", "Negotiation", "Presentation", "PMP",
    "IDS/IPS", "Forensics", "Threat Intelligence",
]

def extract_skills(text):
    """Extract skills from resume text"""
    found_skills = []
    text_lower = text.lower()
    
    for skill in SKILLS_DB:
        # Word boundary matching
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    
    return list(set(found_skills))

def extract_education(text):
    """Extract education information"""
    education = []
    degree_patterns = [
        r"(?i)(B\.?S\.?|B\.?A\.?|Bachelor(?:'s)?)\s+(?:of\s+)?(?:Science|Arts|Engineering|Technology)?\s*(?:in\s+)?([A-Za-z\s]+?)(?:\n|,|\d)",
        r"(?i)(M\.?S\.?|M\.?A\.?|Master(?:'s)?)\s+(?:of\s+)?(?:Science|Arts|Engineering|Technology|Business)?\s*(?:in\s+)?([A-Za-z\s]+?)(?:\n|,|\d)",
        r"(?i)(Ph\.?D\.?|Doctor(?:ate)?)\s+(?:of\s+)?(?:Philosophy)?\s*(?:in\s+)?([A-Za-z\s]+?)(?:\n|,|\d)",
        r"(?i)(B\.?Tech|M\.?Tech|B\.?E\.?|M\.?E\.?)\s*(?:in\s+)?([A-Za-z\s]+?)(?:\n|,|\d)",
        r"(?i)(MBA|BBA|BCA|MCA)\s*(?:in\s+)?([A-Za-z\s]*?)(?:\n|,|\d)",
    ]
    
    for pattern in degree_patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            degree = match[0].strip()
            field = match[1].strip() if len(match) > 1 else ""
            if degree and len(degree) > 1:
                education.append({"degree": degree, "field": field})
    
    return education

def extract_experience_years(text):
    """Estimate years of experience from resume"""
    patterns = [
        r'(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s+)?(?:experience|exp)',
        r'(?:experience|exp)\s*(?:of\s+)?(\d+)\+?\s*(?:years?|yrs?)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return int(match.group(1))
    
    # Count date ranges
    date_pattern = r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{4})\s*[-–]\s*((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{4}|Present|Current)'
    matches = re.findall(date_pattern, text, re.IGNORECASE)
    
    if matches:
        return min(len(matches) * 2, 15)  # Rough estimate
    
    return 0

def parse_resume(file_path):
    """Full resume parsing pipeline"""
    text = extract_text(file_path)
    
    if text.startswith("Error") or text == "Unsupported file format":
        return {"error": text, "raw_text": ""}
    
    skills = extract_skills(text)
    education = extract_education(text)
    experience_years = extract_experience_years(text)
    email = extract_email(text)
    phone = extract_phone(text)
    links = extract_links(text)
    
    # Basic section detection
    sections = {
        "has_summary": bool(re.search(r'(?i)(summary|objective|about|profile)', text)),
        "has_experience": bool(re.search(r'(?i)(experience|work\s*history|employment)', text)),
        "has_education": bool(re.search(r'(?i)(education|academic|qualification)', text)),
        "has_skills": bool(re.search(r'(?i)(skills|technical|technologies|competenc)', text)),
        "has_projects": bool(re.search(r'(?i)(projects?|portfolio)', text)),
        "has_certifications": bool(re.search(r'(?i)(certification|certificate|licensed)', text)),
    }
    
    # Word count and formatting metrics
    words = text.split()
    word_count = len(words)
    line_count = len(text.split('\n'))
    
    parsed = {
        "raw_text": text,
        "email": email,
        "phone": phone,
        "links": links,
        "skills": skills,
        "education": education,
        "experience_years": experience_years,
        "sections": sections,
        "word_count": word_count,
        "line_count": line_count,
    }
    
    return parsed
