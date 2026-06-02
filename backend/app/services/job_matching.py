"""
Job Matching Service
"""
from difflib import SequenceMatcher

class JobMatchingService:
    """Service for matching resumes with job requirements"""
    
    def __init__(self):
        """Initialize job matching service with job database"""
        self.job_database = self._load_job_database()
    
    def _load_job_database(self):
        """Load job roles and their requirements"""
        return {
            'Software Developer': {
                'required': ['Python', 'JavaScript', 'Java', 'Git', 'REST API', 'SQL'],
                'preferred': ['Docker', 'Kubernetes', 'CI/CD', 'Testing', 'Agile']
            },
            'Senior Software Engineer': {
                'required': ['System Design', 'Architecture', '5+ years experience', 'Leadership', 'Code Review'],
                'preferred': ['Cloud (AWS/Azure/GCP)', 'Microservices', 'DevOps']
            },
            'Full Stack Developer': {
                'required': ['React', 'Node.js', 'SQL', 'JavaScript', 'HTML', 'CSS'],
                'preferred': ['Vue', 'MongoDB', 'Docker', 'AWS', 'Agile']
            },
            'Frontend Developer': {
                'required': ['React', 'JavaScript', 'HTML', 'CSS', 'Responsive Design'],
                'preferred': ['TypeScript', 'Vue', 'Angular', 'Testing (Jest)', 'UI/UX']
            },
            'Backend Developer': {
                'required': ['Python', 'Node.js', 'SQL', 'REST API', 'Database Design'],
                'preferred': ['Microservices', 'Message Queues', 'Caching', 'Cloud']
            },
            'Data Scientist': {
                'required': ['Python', 'Machine Learning', 'Statistics', 'SQL', 'Pandas'],
                'preferred': ['TensorFlow', 'PyTorch', 'Deep Learning', 'Big Data', 'Visualization']
            },
            'Data Analyst': {
                'required': ['SQL', 'Excel', 'Python', 'Data Visualization', 'Statistics'],
                'preferred': ['Tableau', 'Power BI', 'R', 'Python Libraries', 'Business Analysis']
            },
            'DevOps Engineer': {
                'required': ['Docker', 'Kubernetes', 'Linux', 'CI/CD', 'AWS/Azure'],
                'preferred': ['Terraform', 'Ansible', 'Python', 'Monitoring', 'Networking']
            },
            'Cloud Architect': {
                'required': ['AWS', 'Azure', 'GCP', 'System Design', 'Security', 'Networking'],
                'preferred': ['Infrastructure as Code', 'DevOps', 'Microservices']
            },
            'QA Engineer': {
                'required': ['Testing', 'Test Automation', 'SQL', 'Python', 'Bug Tracking'],
                'preferred': ['Selenium', 'Jest', 'Performance Testing', 'Agile']
            },
            'Product Manager': {
                'required': ['Product Strategy', 'Analytics', 'Communication', 'Leadership', 'Data Analysis'],
                'preferred': ['Technical Knowledge', 'User Research', 'Wireframing', 'Agile']
            },
            'UI/UX Designer': {
                'required': ['Figma', 'Sketch', 'User Research', 'Prototyping', 'Design Systems'],
                'preferred': ['Adobe XD', 'Usability Testing', 'HTML/CSS', 'Responsive Design']
            },
            'Mobile Developer': {
                'required': ['React Native', 'Flutter', 'Swift', 'Kotlin', 'Mobile UI'],
                'preferred': ['iOS', 'Android', 'Firebase', 'API Integration', 'Testing']
            }
        }
    
    def get_available_job_titles(self):
        """Get list of all available job titles"""
        return list(self.job_database.keys())
    
    def get_job_skills(self, job_title):
        """Get skills for a specific job title"""
        # Case-insensitive lookup
        for title, skills in self.job_database.items():
            if title.lower() == job_title.lower():
                return skills
        return None
    
    def match_skills(self, user_skills, job_title):
        """
        Match user skills with job requirements
        Returns match score and skill breakdown
        """
        job_skills = self.get_job_skills(job_title)
        
        if not job_skills:
            return None
        
        user_skills_lower = [s.lower() for s in (user_skills or [])]
        required_lower = [s.lower() for s in job_skills['required']]
        preferred_lower = [s.lower() for s in job_skills['preferred']]
        
        # Find matching and missing skills
        matching_skills = []
        missing_required = []
        missing_preferred = []
        additional_skills = []
        
        # Check required skills
        for skill in job_skills['required']:
            if self._skill_matches(skill, user_skills_lower):
                matching_skills.append(skill)
            else:
                missing_required.append(skill)
        
        # Check preferred skills
        for skill in job_skills['preferred']:
            if self._skill_matches(skill, user_skills_lower):
                matching_skills.append(skill)
            else:
                missing_preferred.append(skill)
        
        # Find additional user skills
        all_job_skills_lower = required_lower + preferred_lower
        for skill in user_skills:
            if skill.lower() not in all_job_skills_lower:
                if not any(self._skill_matches(job_skill, [skill.lower()]) 
                          for job_skill in job_skills['required'] + job_skills['preferred']):
                    additional_skills.append(skill)
        
        # Calculate match score
        match_score = self._calculate_match_score(
            len(matching_skills),
            len(missing_required),
            len(missing_preferred)
        )
        
        match_percentage = (len(matching_skills) / 
                           (len(job_skills['required']) + len(job_skills['preferred'])) 
                           * 100) if (len(job_skills['required']) + len(job_skills['preferred'])) > 0 else 0
        
        return {
            'match_score': match_score,
            'matching_skills': list(set(matching_skills)),
            'missing_skills': missing_required + missing_preferred,
            'additional_skills': additional_skills[:10],
            'match_percentage': min(match_percentage, 100)
        }
    
    def _skill_matches(self, job_skill, user_skills):
        """Check if a job skill matches any user skill (fuzzy match)"""
        job_skill_lower = job_skill.lower()
        
        for user_skill in user_skills:
            # Exact match
            if job_skill_lower == user_skill:
                return True
            
            # Substring match
            if job_skill_lower in user_skill or user_skill in job_skill_lower:
                return True
            
            # Fuzzy match (90% similarity)
            similarity = SequenceMatcher(None, job_skill_lower, user_skill).ratio()
            if similarity >= 0.9:
                return True
        
        return False
    
    def _calculate_match_score(self, matched, missing_required, missing_preferred):
        """Calculate overall match score (0-100)"""
        total_skills = matched + missing_required + missing_preferred
        
        if total_skills == 0:
            return 0
        
        # Required skills are weighted more
        required_weight = 0.6
        preferred_weight = 0.4
        
        required_total = matched + missing_required
        preferred_total = missing_preferred
        
        required_score = (matched / required_total * 100) if required_total > 0 else 0
        preferred_score = (max(0, matched - missing_required) / (matched - missing_required + preferred_total) * 100) if (matched - missing_required + preferred_total) > 0 else 50
        
        score = (required_score * required_weight) + (preferred_score * preferred_weight)
        
        return min(max(score, 0), 100)
    
    def get_learning_paths(self, missing_skills):
        """Get learning recommendations for missing skills"""
        learning_paths = {}
        
        for skill in missing_skills[:5]:  # Top 5 missing skills
            learning_paths[skill] = self._get_learning_resources(skill)
        
        return learning_paths
    
    def _get_learning_resources(self, skill):
        """Get learning resources for a specific skill"""
        resources = {
            'Python': {
                'platforms': ['Coursera', 'Udemy', 'Codecademy'],
                'courses': ['Python for Beginners', 'Complete Python Bootcamp'],
                'duration': '4-6 weeks'
            },
            'JavaScript': {
                'platforms': ['Codecademy', 'FreeCodeCamp', 'Udemy'],
                'courses': ['JavaScript Basics', 'Interactive JavaScript Course'],
                'duration': '4-8 weeks'
            },
            'React': {
                'platforms': ['React Official Docs', 'Udemy', 'Coursera'],
                'courses': ['React for Beginners', 'Advanced React'],
                'duration': '6-10 weeks'
            },
            'SQL': {
                'platforms': ['Codecademy', 'Mode Analytics SQL', 'Udemy'],
                'courses': ['SQL for Beginners', 'Advanced SQL'],
                'duration': '3-5 weeks'
            },
            'Docker': {
                'platforms': ['A Cloud Guru', 'Udemy', 'Linux Academy'],
                'courses': ['Docker Essentials', 'Mastering Docker'],
                'duration': '5-7 weeks'
            },
            'Kubernetes': {
                'platforms': ['Udemy', 'Coursera', 'Linux Academy'],
                'courses': ['Kubernetes for Beginners', 'CKA Certification'],
                'duration': '8-10 weeks'
            },
            'AWS': {
                'platforms': ['A Cloud Guru', 'Linux Academy', 'Udemy'],
                'courses': ['AWS Solutions Architect', 'AWS Developer'],
                'duration': '8-12 weeks'
            },
            'Machine Learning': {
                'platforms': ['Coursera', 'Andrew Ng ML Course', 'Udemy'],
                'courses': ['Machine Learning A-Z', 'Deep Learning'],
                'duration': '8-12 weeks'
            }
        }
        
        # Default resource if not in database
        default = {
            'platforms': ['Udemy', 'Coursera', 'YouTube'],
            'courses': [f'{skill} Fundamentals', f'Advanced {skill}'],
            'duration': '4-8 weeks'
        }
        
        return resources.get(skill, default)
    
    def find_matching_jobs(self, user_skills):
        """Find job titles matching user skills"""
        job_matches = []
        
        for job_title, job_skills in self.job_database.items():
            match_result = self.match_skills(user_skills, job_title)
            if match_result:
                job_matches.append({
                    'job_title': job_title,
                    'match_score': match_result['match_score'],
                    'match_percentage': match_result['match_percentage'],
                    'missing_skills': match_result['missing_skills'][:3]
                })
        
        # Sort by match score
        job_matches.sort(key=lambda x: x['match_score'], reverse=True)
        
        return job_matches[:10]  # Return top 10
