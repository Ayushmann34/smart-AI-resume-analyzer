"""
AI-powered resume analysis using Google Gemini API
"""

import os
import json
import re
from resume_parser import SKILLS_DB

def get_gemini_model():
    """Initialize Gemini model"""
    try:
        import google.generativeai as genai
        api_key = os.getenv('GEMINI_API_KEY', '')
        if not api_key or api_key == 'your_gemini_api_key_here':
            return None
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')
        return model
    except Exception:
        return None

def calculate_scores(parsed_data, job_role_skills=None):
    """Calculate resume scores based on parsed data"""
    scores = {
        "skills": 0,
        "experience": 0,
        "education": 0,
        "projects": 0,
        "formatting": 0,
        "overall": 0
    }
    
    sections = parsed_data.get("sections", {})
    skills = parsed_data.get("skills", [])
    education = parsed_data.get("education", [])
    exp_years = parsed_data.get("experience_years", 0)
    word_count = parsed_data.get("word_count", 0)
    
    # Skills score (0-100)
    if len(skills) >= 15:
        scores["skills"] = 95
    elif len(skills) >= 10:
        scores["skills"] = 80
    elif len(skills) >= 6:
        scores["skills"] = 65
    elif len(skills) >= 3:
        scores["skills"] = 45
    else:
        scores["skills"] = 20
    
    # Experience score
    if sections.get("has_experience"):
        if exp_years >= 5:
            scores["experience"] = 90
        elif exp_years >= 3:
            scores["experience"] = 75
        elif exp_years >= 1:
            scores["experience"] = 60
        else:
            scores["experience"] = 45
    else:
        scores["experience"] = 15
    
    # Education score
    if education:
        scores["education"] = 80
        if any("master" in str(e.get("degree", "")).lower() or "m.s" in str(e.get("degree", "")).lower() or "mtech" in str(e.get("degree", "")).lower() for e in education):
            scores["education"] = 95
        if any("phd" in str(e.get("degree", "")).lower() or "doctor" in str(e.get("degree", "")).lower() for e in education):
            scores["education"] = 100
    elif sections.get("has_education"):
        scores["education"] = 55
    else:
        scores["education"] = 15
    
    # Projects score
    if sections.get("has_projects"):
        scores["projects"] = 75
        if sections.get("has_certifications"):
            scores["projects"] = 88
    else:
        scores["projects"] = 20
    
    # Formatting score
    formatting = 50
    if sections.get("has_summary"):
        formatting += 10
    if sections.get("has_experience"):
        formatting += 10
    if sections.get("has_education"):
        formatting += 8
    if sections.get("has_skills"):
        formatting += 10
    if 300 <= word_count <= 1200:
        formatting += 12
    elif word_count > 1200:
        formatting -= 5
    
    scores["formatting"] = min(formatting, 100)
    
    # Overall score (weighted average)
    scores["overall"] = int(
        scores["skills"] * 0.30 +
        scores["experience"] * 0.25 +
        scores["education"] * 0.15 +
        scores["projects"] * 0.15 +
        scores["formatting"] * 0.15
    )
    
    return scores

def match_job_skills(resume_skills, required_skills, preferred_skills):
    """Match resume skills against job role requirements"""
    resume_skills_lower = [s.lower() for s in resume_skills]
    
    matching_required = []
    missing_required = []
    matching_preferred = []
    missing_preferred = []
    
    for skill in required_skills:
        if skill.lower() in resume_skills_lower:
            matching_required.append(skill)
        else:
            missing_required.append(skill)
    
    for skill in preferred_skills:
        if skill.lower() in resume_skills_lower:
            matching_preferred.append(skill)
        else:
            missing_preferred.append(skill)
    
    total = len(required_skills) + len(preferred_skills)
    matched = len(matching_required) + len(matching_preferred)
    match_percentage = int((matched / total * 100)) if total > 0 else 0
    
    return {
        "match_percentage": match_percentage,
        "matching_required": matching_required,
        "missing_required": missing_required,
        "matching_preferred": matching_preferred,
        "missing_preferred": missing_preferred,
    }

def generate_feedback(parsed_data, scores):
    """Generate section-wise feedback"""
    feedback = {
        "strengths": [],
        "improvements": [],
        "tips": []
    }
    
    sections = parsed_data.get("sections", {})
    skills = parsed_data.get("skills", [])
    
    # Strengths
    if scores["skills"] >= 70:
        feedback["strengths"].append(f"Strong skill set with {len(skills)} relevant skills identified")
    if scores["experience"] >= 70:
        feedback["strengths"].append("Good work experience section")
    if scores["education"] >= 70:
        feedback["strengths"].append("Education section is well-documented")
    if sections.get("has_summary"):
        feedback["strengths"].append("Resume includes a professional summary/objective")
    if sections.get("has_projects"):
        feedback["strengths"].append("Projects section demonstrates practical experience")
    if sections.get("has_certifications"):
        feedback["strengths"].append("Certifications add credibility to your profile")
    if parsed_data.get("links"):
        feedback["strengths"].append("Professional links (GitHub/LinkedIn) are included")
    
    # Improvements
    if scores["skills"] < 60:
        feedback["improvements"].append("Add more relevant technical skills to your resume")
    if not sections.get("has_summary"):
        feedback["improvements"].append("Add a professional summary at the top of your resume")
    if not sections.get("has_projects"):
        feedback["improvements"].append("Include a projects section to showcase practical work")
    if not sections.get("has_certifications"):
        feedback["improvements"].append("Consider adding relevant certifications")
    if scores["experience"] < 50:
        feedback["improvements"].append("Expand your experience section with more details and metrics")
    if not parsed_data.get("links"):
        feedback["improvements"].append("Add links to your GitHub, LinkedIn, or portfolio")
    word_count = parsed_data.get("word_count", 0)
    if word_count < 200:
        feedback["improvements"].append("Resume is too short. Add more detail to each section")
    elif word_count > 1500:
        feedback["improvements"].append("Resume is too long. Keep it concise (1-2 pages)")
    
    # Tips
    feedback["tips"] = [
        "Use action verbs to start bullet points (e.g., 'Developed', 'Implemented', 'Led')",
        "Quantify achievements with numbers and metrics where possible",
        "Tailor your resume keywords to match the target job description",
        "Use a clean, consistent formatting style throughout",
        "Keep your resume to 1-2 pages for most roles",
    ]
    
    if not feedback["strengths"]:
        feedback["strengths"].append("Resume uploaded and parsed successfully")
    
    return feedback

def get_ai_suggestions(parsed_data, job_role=""):
    """Get AI-powered suggestions using Gemini"""
    model = get_gemini_model()
    if not model:
        return {
            "bullet_points": ["Configure GEMINI_API_KEY in .env for AI-powered suggestions"],
            "keywords": ["Add your Gemini API key to unlock keyword optimization"],
            "summary_suggestion": "Set up AI integration by adding your Gemini API key to the .env file for personalized resume suggestions.",
            "ats_tips": ["API key required for ATS optimization tips"]
        }
    
    skills = parsed_data.get("skills", [])
    sections = parsed_data.get("sections", {})
    raw_text = parsed_data.get("raw_text", "")[:3000]  # Limit to 3000 chars
    
    prompt = f"""Analyze this resume and provide suggestions in JSON format.
Resume text (truncated): {raw_text}

Skills found: {', '.join(skills[:20])}
Target job role: {job_role or 'General'}

Respond with ONLY valid JSON in this exact format:
{{
    "bullet_points": ["3-5 improved bullet point suggestions for experience section"],
    "keywords": ["5-8 important ATS keywords to add"],
    "summary_suggestion": "A professional summary paragraph tailored for the role",
    "ats_tips": ["3-5 ATS optimization tips specific to this resume"]
}}"""
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        # Extract JSON from response
        json_match = re.search(r'\{[\s\S]*\}', text)
        if json_match:
            return json.loads(json_match.group())
    except Exception as e:
        pass
    
    return {
        "bullet_points": ["Error getting AI suggestions. Check your API key."],
        "keywords": [],
        "summary_suggestion": "",
        "ats_tips": []
    }

def calculate_ats_score(parsed_data):
    """Calculate ATS compatibility score"""
    score = 50  # Base score
    sections = parsed_data.get("sections", {})
    
    if sections.get("has_summary"):
        score += 8
    if sections.get("has_experience"):
        score += 10
    if sections.get("has_education"):
        score += 8
    if sections.get("has_skills"):
        score += 10
    if parsed_data.get("email"):
        score += 5
    if parsed_data.get("phone"):
        score += 5
    if len(parsed_data.get("skills", [])) >= 5:
        score += 4
    
    return min(score, 100)
