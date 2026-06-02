# Testing Guide - AI Resume Analyzer

Complete guide for testing the AI Resume Analyzer application.

---

## 🧪 Testing Categories

### 1. Manual Testing (UI)
### 2. API Testing
### 3. Integration Testing
### 4. Security Testing

---

## 📝 Manual UI Testing

### Test Case 1: User Registration
**Steps:**
1. Navigate to http://localhost:3000
2. Click "Get Started"
3. Fill registration form:
   - Username: testuser123
   - Email: test@example.com
   - Password: TestPass123!
   - First Name: John
   - Last Name: Doe
4. Click "Register"

**Expected Result:**
✅ User registered successfully
✅ Automatically logged in
✅ Redirected to dashboard

**Test Data:**
```
Username: testuser123
Email: test@example.com
Password: TestPass123! (min 8 chars)
```

---

### Test Case 2: User Login
**Steps:**
1. Click "Sign In" on home page
2. Enter credentials:
   - Username: testuser123
   - Password: TestPass123!
3. Click "Login"

**Expected Result:**
✅ Login successful
✅ Redirected to dashboard
✅ Token stored in localStorage

---

### Test Case 3: Resume Upload
**Steps:**
1. From dashboard, click "Upload Resume"
2. Select test resume file (sample files provided)
3. Drag and drop or use file browser
4. Click "Upload"

**Expected Result:**
✅ File upload success message
✅ Resume preview shown
✅ Redirected to analysis page

**Supported Formats:**
- PDF
- DOCX (Word document)
- TXT (Plain text)

**File Size Limit:** 16 MB

---

### Test Case 4: Resume Analysis
**Steps:**
1. After upload, view analysis results
2. Check different tabs:
   - Overview (scores chart)
   - Details (breakdown)
   - Skills (pie chart)
   - Suggestions (AI feedback)
3. Review job matching if provided

**Expected Result:**
✅ All scores displayed (0-100)
✅ Charts render correctly
✅ Suggestions show improvements

**Score Breakdown:**
- Overall Score: 0-100
- Skills: 0-100
- Experience: 0-100
- Education: 0-100
- Formatting: 0-100
- ATS Score: 0-100

---

### Test Case 5: Job Matching
**Steps:**
1. Navigate to "Job Match"
2. Select a job role (e.g., "Software Developer")
3. Enter your skills (comma-separated):
   - Python, JavaScript, React
4. Click "Match Skills"

**Expected Result:**
✅ Match score displayed (0-100)
✅ Matching skills highlighted
✅ Missing skills identified
✅ Match percentage shown

---

### Test Case 6: Profile Management
**Steps:**
1. Click "Profile" in sidebar
2. Tab 1 - Update Information:
   - Change first/last name
   - Update email
   - Add bio
   - Click "Save Changes"
3. Tab 2 - Change Password:
   - Enter current password
   - Enter new password
   - Confirm new password
   - Click "Change Password"

**Expected Result:**
✅ Profile updated successfully
✅ Password changed successfully
✅ Success messages appear

---

### Test Case 7: Resume History
**Steps:**
1. Go to Dashboard
2. View "Recent Activity" section
3. Click on previous analysis
4. Verify resume details load

**Expected Result:**
✅ Previous analyses list correctly
✅ Clicking shows full details
✅ Can download or delete

---

### Test Case 8: Logout
**Steps:**
1. Click "Logout" button in sidebar
2. Confirm logout

**Expected Result:**
✅ Logged out successfully
✅ Token removed from localStorage
✅ Redirected to login page

---

## 🔌 API Testing

### Test Using cURL

#### 1. Register
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "apitest",
    "email": "api@test.com",
    "password": "ApiTest123!",
    "first_name": "API",
    "last_name": "User"
  }'
```

**Expected:**
- Status: 201
- Contains: user object, access_token

#### 2. Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "apitest",
    "password": "ApiTest123!"
  }'
```

**Save the returned token for next requests**

#### 3. Get Profile
```bash
TOKEN="your_token_here"
curl -X GET http://localhost:5000/api/auth/profile \
  -H "Authorization: Bearer $TOKEN"
```

#### 4. Upload Resume
```bash
TOKEN="your_token_here"
curl -X POST http://localhost:5000/api/resume/upload \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@path/to/resume.pdf"
```

#### 5. List Resumes
```bash
TOKEN="your_token_here"
curl -X GET http://localhost:5000/api/resume/list \
  -H "Authorization: Bearer $TOKEN"
```

#### 6. Analyze Resume
```bash
TOKEN="your_token_here"
RESUME_ID="from_previous_response"
curl -X POST http://localhost:5000/api/analysis/analyze \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "resume_id": "'"$RESUME_ID"'",
    "job_title": "Software Developer"
  }'
```

#### 7. Get Job Titles
```bash
curl -X GET http://localhost:5000/api/jobs/titles
```

#### 8. Get Job Skills
```bash
curl -X GET http://localhost:5000/api/jobs/skills/Software%20Developer
```

#### 9. Match Skills
```bash
curl -X POST http://localhost:5000/api/jobs/matching \
  -H "Content-Type: application/json" \
  -d '{
    "user_skills": ["Python", "JavaScript", "React"],
    "job_title": "Frontend Developer"
  }'
```

---

### Test Using Postman

1. Import collection from [API_DOCUMENTATION.md](./API_DOCUMENTATION.md)
2. Set up environment:
   - base_url: http://localhost:5000/api
   - token: (auto-populated after login)
3. Create requests for all endpoints
4. Run tests in collection order

**Postman Collection Template:**
```json
{
  "info": {
    "name": "AI Resume Analyzer",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0"
  },
  "item": [
    {
      "name": "Auth",
      "item": [
        {"name": "Register", "request": {...}},
        {"name": "Login", "request": {...}}
      ]
    }
  ]
}
```

---

## 🔄 Integration Testing

### Test Flow 1: Complete User Journey
```
1. Register new account
2. Login
3. Upload resume
4. View analysis
5. Check job matching
6. Update profile
7. Logout
8. Login again
✓ All steps should work seamlessly
```

### Test Flow 2: Resume Operations
```
1. Upload first resume
2. List all resumes
3. Upload second resume
4. Analyze both resumes
5. Compare scores
6. Archive first resume
7. Verify archived resume doesn't appear in list
✓ Resume management should be complete
```

### Test Flow 3: Job Matching Flow
```
1. Extract skills from resume
2. Get available job titles
3. Match against each job
4. Get recommendations for missing skills
5. Search for similar jobs
✓ Job matching workflow should complete
```

---

## 🔐 Security Testing

### Test Case 1: Invalid Token
```bash
curl -X GET http://localhost:5000/api/auth/profile \
  -H "Authorization: Bearer invalid_token"
```
**Expected:** 401 Unauthorized

### Test Case 2: Missing Authorization
```bash
curl -X GET http://localhost:5000/api/auth/profile
```
**Expected:** 401 Unauthorized

### Test Case 3: Expired Token
1. Login
2. Wait for token expiration (in development)
3. Try to access protected endpoint
**Expected:** 401 Unauthorized, redirect to login

### Test Case 4: SQL Injection Prevention
```bash
# Try injection in username
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin\" OR \"1\"=\"1",
    "password": "anything"
  }'
```
**Expected:** Login fails, no data exposed

### Test Case 5: File Upload Validation
**Test 1: Invalid file type**
```bash
# Try uploading .exe file
curl -X POST http://localhost:5000/api/resume/upload \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@malware.exe"
```
**Expected:** 400 Bad Request, file type error

**Test 2: File size limit**
```bash
# Try uploading 20MB file (limit is 16MB)
curl -X POST http://localhost:5000/api/resume/upload \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@large_file.pdf"
```
**Expected:** 413 Payload Too Large

### Test Case 6: CORS Headers
```bash
curl -X OPTIONS http://localhost:5000/api/auth/login \
  -H "Origin: http://localhost:3000" \
  -H "Access-Control-Request-Method: POST" \
  -v
```
**Expected:** CORS headers present in response

### Test Case 7: Cross-Site Scripting (XSS)
1. Try adding JavaScript in profile bio:
```javascript
<script>alert('XSS')</script>
```
**Expected:** Script doesn't execute, sanitized

---

## 📊 Performance Testing

### Load Testing Scenarios

**Scenario 1: Single User Multiple Operations**
```
- Upload 5 resumes sequentially
- Analyze each resume
- Match each against 5 jobs
✓ No performance degradation
```

**Scenario 2: Concurrent Requests**
```
- 10 simultaneous login attempts
- 10 resume uploads in parallel
- 10 analysis requests
✓ No timeouts or errors
```

**Scenario 3: Large File Processing**
```
- Upload 16MB PDF resume
- Extract text and parse
- Perform full analysis
✓ Complete within 30 seconds
```

---

## ✅ Testing Checklist

### Frontend
- [ ] Home page loads correctly
- [ ] Navigation works across all pages
- [ ] Forms validate input
- [ ] Error messages display
- [ ] Success messages display
- [ ] Responsive design (mobile, tablet, desktop)
- [ ] Charts render correctly
- [ ] Images load properly
- [ ] Links are functional
- [ ] Logout clears local storage

### Backend
- [ ] All 19 API endpoints respond
- [ ] Authentication works correctly
- [ ] Token validation works
- [ ] Database writes/reads correctly
- [ ] File upload/download works
- [ ] Error responses are descriptive
- [ ] CORS is configured
- [ ] Rate limiting (if implemented)
- [ ] Logging is functional
- [ ] Environment variables load

### Database
- [ ] Tables created correctly
- [ ] Relationships are intact
- [ ] Indexes exist
- [ ] Data persists after restart
- [ ] Transactions are atomic
- [ ] Cascading deletes work

### Security
- [ ] Passwords are hashed
- [ ] Tokens are valid
- [ ] SQL injection prevented
- [ ] XSS prevented
- [ ] CSRF prevention ready
- [ ] File uploads validated
- [ ] Sensitive data not exposed
- [ ] HTTPS configuration ready

---

## 🐛 Bug Report Template

```markdown
## Bug: [Title]
**Severity:** Critical/High/Medium/Low

### Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

### Expected Behavior
What should happen

### Actual Behavior
What actually happens

### Screenshots
[If applicable]

### Environment
- OS: [Windows/Mac/Linux]
- Browser: [Chrome/Firefox/Safari]
- Backend Version: [version]
- Frontend Version: [version]

### Additional Context
Any other info
```

---

## 📈 Test Coverage Goals

**Recommended Coverage:**
- Backend: 80%+ (critical functions)
- Frontend: 70%+ (components and pages)
- Integration: 90%+ (API flows)

**Current Status:**
- Unit Tests: Not included (ready for addition)
- Integration Tests: Manual (automate with test framework)
- E2E Tests: Not included (ready for Cypress/Playwright)

---

## 🔄 Continuous Testing

### Automated Test Suite (Future)
```bash
# Unit tests
pytest tests/unit/

# Integration tests
pytest tests/integration/

# E2E tests
cypress run

# Coverage report
pytest --cov
```

---

## 📞 Testing Support

For testing assistance:
1. Check test case details above
2. Refer to API documentation
3. Review error messages in browser console
4. Check backend logs: `docker logs resume-analyzer-backend`

---

## ✨ Test Data

### Sample Users
```
Username: testuser1
Password: Test123456!

Username: testuser2
Password: Test123456!
```

### Sample Resume
[Create a simple resume file with these sections:]
```
John Doe
john@example.com
555-1234

SKILLS:
Python, JavaScript, React, Node.js, Docker

EXPERIENCE:
Senior Developer at TechCorp (2020-2024)
- Built and deployed production applications
- Led team of 5 developers

EDUCATION:
BS Computer Science, State University (2020)

PROJECTS:
E-commerce Platform - Led full stack development
```

---

<div align="center">

**Happy Testing! 🚀**

Report all issues and improvements

</div>
