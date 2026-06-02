# API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
All endpoints (except `/auth/register` and `/auth/login`) require a JWT token in the Authorization header:
```
Authorization: Bearer <your_access_token>
```

---

## Authentication Endpoints

### 1. Register User
**POST** `/auth/register`

Register a new user account.

**Request Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response (201):**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": "uuid",
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe"
  },
  "access_token": "jwt_token_here"
}
```

### 2. Login User
**POST** `/auth/login`

Login to existing account.

**Request Body:**
```json
{
  "username": "johndoe",
  "password": "securepassword"
}
```

**Response (200):**
```json
{
  "message": "Login successful",
  "user": {
    "id": "uuid",
    "username": "johndoe",
    "email": "john@example.com"
  },
  "access_token": "jwt_token_here"
}
```

### 3. Get Profile
**GET** `/auth/profile`

Get current user's profile information.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200):**
```json
{
  "user": {
    "id": "uuid",
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "bio": "Software developer",
    "created_at": "2024-01-01T00:00:00"
  },
  "resumes_count": 5,
  "analyses_count": 3
}
```

### 4. Update Profile
**PUT** `/auth/profile`

Update user profile information.

**Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "newemail@example.com",
  "bio": "Updated bio"
}
```

**Response (200):**
```json
{
  "message": "Profile updated successfully",
  "user": { ... }
}
```

### 5. Change Password
**POST** `/auth/change-password`

Change user password.

**Request Body:**
```json
{
  "current_password": "oldpassword",
  "new_password": "newpassword"
}
```

**Response (200):**
```json
{
  "message": "Password changed successfully"
}
```

---

## Resume Endpoints

### 1. Upload Resume
**POST** `/resume/upload`

Upload a new resume file.

**Headers:**
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Form Data:**
```
file: <resume_file> (PDF, DOCX, or TXT)
```

**Response (201):**
```json
{
  "message": "Resume uploaded successfully",
  "resume": {
    "id": "uuid",
    "filename": "resume.pdf",
    "file_type": "pdf",
    "full_name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "skills": ["Python", "JavaScript", "React"],
    "experience": [...],
    "education": [...],
    "created_at": "2024-01-01T00:00:00"
  }
}
```

### 2. List Resumes
**GET** `/resume/list`

Get all resumes for current user.

**Response (200):**
```json
{
  "count": 5,
  "resumes": [
    {
      "id": "uuid",
      "filename": "resume.pdf",
      "created_at": "2024-01-01T00:00:00",
      ...
    }
  ]
}
```

### 3. Get Resume Details
**GET** `/resume/{resume_id}`

Get detailed information about a specific resume.

**Response (200):**
```json
{
  "id": "uuid",
  "filename": "resume.pdf",
  "full_name": "John Doe",
  "skills": [...],
  "experience": [...],
  "education": [...]
}
```

### 4. Delete Resume
**DELETE** `/resume/{resume_id}`

Delete a resume.

**Response (200):**
```json
{
  "message": "Resume deleted successfully"
}
```

### 5. Archive Resume
**PUT** `/resume/{resume_id}/archive`

Archive a resume without deleting it.

**Response (200):**
```json
{
  "message": "Resume archived successfully"
}
```

---

## Analysis Endpoints

### 1. Analyze Resume
**POST** `/analysis/analyze`

Analyze a resume and get AI-powered feedback.

**Request Body:**
```json
{
  "resume_id": "uuid",
  "job_title": "Software Developer"  // Optional
}
```

**Response (201):**
```json
{
  "message": "Analysis completed successfully",
  "analysis": {
    "id": "uuid",
    "overall_score": 78.5,
    "skills_score": 85,
    "experience_score": 75,
    "education_score": 70,
    "formatting_score": 80,
    "ats_score": 78,
    "job_title": "Software Developer",
    "job_match_score": 82,
    "matching_skills": ["Python", "JavaScript"],
    "missing_skills": ["Docker", "Kubernetes"],
    "strengths": ["Strong technical background", ...],
    "improvements": ["Add more certifications", ...],
    "keyword_suggestions": ["Agile", "CI/CD", ...],
    "ai_suggestions": {...}
  }
}
```

### 2. List Analyses
**GET** `/analysis/list`

Get all analyses for current user.

**Response (200):**
```json
{
  "count": 3,
  "analyses": [...]
}
```

### 3. Get Analysis Details
**GET** `/analysis/{analysis_id}`

Get detailed analysis results.

**Response (200):**
```json
{
  "id": "uuid",
  "overall_score": 78.5,
  ...
}
```

### 4. Get Analyses for Resume
**GET** `/analysis/resume/{resume_id}`

Get all analyses for a specific resume.

**Response (200):**
```json
{
  "count": 2,
  "analyses": [...]
}
```

---

## Job Matching Endpoints

### 1. Get Job Titles
**GET** `/jobs/titles`

Get list of available job titles.

**Response (200):**
```json
{
  "count": 13,
  "job_titles": [
    "Software Developer",
    "Data Scientist",
    ...
  ]
}
```

### 2. Get Job Skills
**GET** `/jobs/skills/{job_title}`

Get required and preferred skills for a job title.

**Response (200):**
```json
{
  "job_title": "Software Developer",
  "required_skills": ["Python", "JavaScript", "Git"],
  "preferred_skills": ["Docker", "Kubernetes"],
  "total_skills": 5
}
```

### 3. Match Skills
**POST** `/jobs/matching`

Match user skills with job requirements.

**Request Body:**
```json
{
  "user_skills": ["Python", "JavaScript", "React"],
  "job_title": "Full Stack Developer"
}
```

**Response (200):**
```json
{
  "job_title": "Full Stack Developer",
  "match_score": 85.5,
  "matching_skills": ["Python", "JavaScript", "React"],
  "missing_skills": ["Docker", "Kubernetes"],
  "additional_skills": ["Vue"],
  "match_percentage": 75.0
}
```

### 4. Get Recommendations
**POST** `/jobs/recommendations`

Get learning paths for missing skills.

**Request Body:**
```json
{
  "missing_skills": ["Docker", "Kubernetes"]
}
```

**Response (200):**
```json
{
  "recommendations": {
    "Docker": {
      "platforms": ["A Cloud Guru", "Udemy"],
      "courses": ["Docker Essentials", "Mastering Docker"],
      "duration": "5-7 weeks"
    },
    ...
  }
}
```

### 5. Search Jobs
**POST** `/jobs/search`

Find job recommendations based on user skills.

**Request Body:**
```json
{
  "user_skills": ["Python", "Machine Learning", "Data Analysis"]
}
```

**Response (200):**
```json
{
  "count": 3,
  "recommendations": [
    {
      "job_title": "Data Scientist",
      "match_score": 92.5,
      "match_percentage": 85,
      "missing_skills": ["Deep Learning", "Big Data"]
    },
    ...
  ]
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Missing required fields"
}
```

### 401 Unauthorized
```json
{
  "error": "Invalid credentials"
}
```

### 404 Not Found
```json
{
  "error": "Resume not found"
}
```

### 409 Conflict
```json
{
  "error": "Username already exists"
}
```

### 500 Internal Server Error
```json
{
  "error": "An unexpected error occurred"
}
```

---

## Rate Limiting

- No explicit rate limiting currently implemented
- Recommended: Implement rate limiting in production

---

## CORS

- Frontend URL configuration in environment variables
- Allowed methods: GET, POST, PUT, DELETE, OPTIONS
- Allowed headers: Content-Type, Authorization

---

## Authentication Token

JWT tokens contain user ID and expire after 30 days in production.

Decode token to see payload:
```
{
  "sub": "user_id",
  "iat": 1234567890,
  "exp": 1234567890
}
```

---

## Testing Endpoints

Using cURL:

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"testpass123"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'

# Get Profile (with token)
curl -X GET http://localhost:5000/api/auth/profile \
  -H "Authorization: Bearer YOUR_TOKEN"
```

Using Postman or similar tools:
1. Set up environment variable for base_url and token
2. Create requests for each endpoint
3. Use pre-request scripts for automatic token management

---

## Support

For issues or questions, refer to [SETUP_DEPLOYMENT.md](./SETUP_DEPLOYMENT.md)
