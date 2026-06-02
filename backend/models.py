"""
Database models using SQLAlchemy
"""

import sqlite3
import os
import json
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'resume_analyzer.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.executescript('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            avatar_url TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            filepath TEXT NOT NULL,
            raw_text TEXT,
            parsed_data TEXT,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
        
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            overall_score INTEGER DEFAULT 0,
            skills_score INTEGER DEFAULT 0,
            experience_score INTEGER DEFAULT 0,
            education_score INTEGER DEFAULT 0,
            projects_score INTEGER DEFAULT 0,
            formatting_score INTEGER DEFAULT 0,
            skills_found TEXT DEFAULT '[]',
            skills_missing TEXT DEFAULT '[]',
            experience_data TEXT DEFAULT '{}',
            education_data TEXT DEFAULT '{}',
            projects_data TEXT DEFAULT '{}',
            feedback TEXT DEFAULT '{}',
            ai_suggestions TEXT DEFAULT '{}',
            job_role TEXT DEFAULT '',
            ats_score INTEGER DEFAULT 0,
            analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (resume_id) REFERENCES resumes(id),
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
        
        CREATE TABLE IF NOT EXISTS job_roles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT DEFAULT '',
            required_skills TEXT DEFAULT '[]',
            preferred_skills TEXT DEFAULT '[]',
            description TEXT DEFAULT ''
        );
    ''')
    
    # Seed job roles if empty
    cursor.execute("SELECT COUNT(*) FROM job_roles")
    if cursor.fetchone()[0] == 0:
        seed_job_roles(cursor)
    
    conn.commit()
    conn.close()

def seed_job_roles(cursor):
    roles = [
        {
            "title": "Software Developer",
            "category": "Engineering",
            "required_skills": ["Python", "JavaScript", "Git", "SQL", "Data Structures", "Algorithms", "REST API", "Problem Solving"],
            "preferred_skills": ["React", "Node.js", "Docker", "AWS", "TypeScript", "CI/CD", "MongoDB", "Redis"],
            "description": "Designs, develops, and maintains software applications"
        },
        {
            "title": "Data Analyst",
            "category": "Data",
            "required_skills": ["SQL", "Excel", "Python", "Statistics", "Data Visualization", "Tableau", "Power BI", "Data Cleaning"],
            "preferred_skills": ["R", "Machine Learning", "Pandas", "NumPy", "ETL", "BigQuery", "Looker", "A/B Testing"],
            "description": "Analyzes data to provide actionable business insights"
        },
        {
            "title": "Data Scientist",
            "category": "Data",
            "required_skills": ["Python", "Machine Learning", "Statistics", "SQL", "Pandas", "NumPy", "Scikit-learn", "Data Visualization"],
            "preferred_skills": ["TensorFlow", "PyTorch", "Deep Learning", "NLP", "R", "Spark", "AWS", "Docker"],
            "description": "Uses advanced analytics and ML to solve complex problems"
        },
        {
            "title": "Frontend Developer",
            "category": "Engineering",
            "required_skills": ["HTML", "CSS", "JavaScript", "React", "Responsive Design", "Git", "REST API", "TypeScript"],
            "preferred_skills": ["Next.js", "Vue.js", "Tailwind CSS", "Webpack", "Testing", "Figma", "GraphQL", "Performance Optimization"],
            "description": "Builds user-facing web interfaces and experiences"
        },
        {
            "title": "Backend Developer",
            "category": "Engineering",
            "required_skills": ["Python", "Node.js", "SQL", "REST API", "Git", "Database Design", "Authentication", "Server Management"],
            "preferred_skills": ["Docker", "Kubernetes", "AWS", "Microservices", "Redis", "GraphQL", "CI/CD", "Message Queues"],
            "description": "Develops server-side logic and APIs"
        },
        {
            "title": "Full Stack Developer",
            "category": "Engineering",
            "required_skills": ["JavaScript", "React", "Node.js", "SQL", "HTML", "CSS", "Git", "REST API"],
            "preferred_skills": ["TypeScript", "Docker", "AWS", "MongoDB", "GraphQL", "CI/CD", "Testing", "Redis"],
            "description": "Develops both frontend and backend of web applications"
        },
        {
            "title": "DevOps Engineer",
            "category": "Engineering",
            "required_skills": ["Linux", "Docker", "CI/CD", "AWS", "Git", "Bash", "Terraform", "Monitoring"],
            "preferred_skills": ["Kubernetes", "Ansible", "Jenkins", "Python", "Networking", "Security", "GCP", "Azure"],
            "description": "Manages infrastructure and deployment pipelines"
        },
        {
            "title": "Machine Learning Engineer",
            "category": "AI/ML",
            "required_skills": ["Python", "Machine Learning", "TensorFlow", "PyTorch", "Mathematics", "Statistics", "Data Preprocessing", "Model Deployment"],
            "preferred_skills": ["Deep Learning", "NLP", "Computer Vision", "MLOps", "Docker", "AWS", "Spark", "Kubernetes"],
            "description": "Builds and deploys machine learning models at scale"
        },
        {
            "title": "UI/UX Designer",
            "category": "Design",
            "required_skills": ["Figma", "User Research", "Wireframing", "Prototyping", "Design Systems", "Typography", "Color Theory", "Usability Testing"],
            "preferred_skills": ["Adobe XD", "Sketch", "HTML", "CSS", "Animation", "Accessibility", "Information Architecture", "A/B Testing"],
            "description": "Designs intuitive and visually appealing user interfaces"
        },
        {
            "title": "Project Manager",
            "category": "Management",
            "required_skills": ["Project Planning", "Agile", "Scrum", "Communication", "Risk Management", "Stakeholder Management", "Budgeting", "Leadership"],
            "preferred_skills": ["Jira", "Confluence", "PMP", "Data Analysis", "Negotiation", "Kanban", "MS Project", "Presentation"],
            "description": "Leads project planning and execution across teams"
        },
        {
            "title": "Cybersecurity Analyst",
            "category": "Security",
            "required_skills": ["Network Security", "SIEM", "Incident Response", "Vulnerability Assessment", "Firewalls", "Linux", "Risk Assessment", "Compliance"],
            "preferred_skills": ["Penetration Testing", "Python", "Cloud Security", "Forensics", "IDS/IPS", "SOAR", "Threat Intelligence", "Certifications"],
            "description": "Protects systems and networks from cyber threats"
        },
        {
            "title": "Cloud Engineer",
            "category": "Engineering",
            "required_skills": ["AWS", "Azure", "Linux", "Networking", "Docker", "Terraform", "CI/CD", "Security"],
            "preferred_skills": ["Kubernetes", "Python", "Serverless", "GCP", "Monitoring", "Cost Optimization", "Ansible", "Microservices"],
            "description": "Designs and manages cloud infrastructure"
        }
    ]
    
    for role in roles:
        cursor.execute(
            "INSERT INTO job_roles (title, category, required_skills, preferred_skills, description) VALUES (?, ?, ?, ?, ?)",
            (role["title"], role["category"], json.dumps(role["required_skills"]), json.dumps(role["preferred_skills"]), role["description"])
        )
