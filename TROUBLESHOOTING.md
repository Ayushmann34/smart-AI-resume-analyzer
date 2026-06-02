# Troubleshooting Guide - AI Resume Analyzer

## 🔧 Common Issues & Solutions

---

## 🌐 Frontend Issues

### Issue 1: Port 3000 Already in Use

**Error Message:**
```
Port 3000 is already in use
```

**Windows Solution:**
```powershell
# Find process using port 3000
netstat -ano | findstr :3000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F

# Or use different port
PORT=3001 npm start
```

**Mac/Linux Solution:**
```bash
# Find and kill process
lsof -i :3000
kill -9 <PID>

# Or use different port
PORT=3001 npm start
```

---

### Issue 2: Module Not Found Errors

**Error Message:**
```
Cannot find module 'react'
```

**Solution:**
```bash
cd frontend
npm install
npm cache clean --force
rm -rf node_modules
npm install
```

---

### Issue 3: API Connection Failed

**Error Message:**
```
Failed to fetch from http://localhost:5000/api/...
```

**Steps:**
1. Check backend is running:
   ```bash
   curl http://localhost:5000/api/auth/login
   ```

2. Verify API URL in `.env`:
   ```
   REACT_APP_API_URL=http://localhost:5000/api
   ```

3. Check frontend `.env` exists:
   ```bash
   ls -la frontend/.env
   ```

4. Restart frontend:
   ```bash
   npm start
   ```

---

### Issue 4: CORS Error

**Error Message:**
```
Access to XMLHttpRequest at 'http://localhost:5000/api/...' from origin 
'http://localhost:3000' has been blocked by CORS policy
```

**Solution:**
1. Check backend running on port 5000:
   ```bash
   curl -i http://localhost:5000/api/auth/login
   ```

2. Verify CORS configuration in `backend/app/__init__.py`

3. Restart backend

---

### Issue 5: Blank White Screen

**Cause:** Missing environment variables or build errors

**Debug Steps:**
1. Check browser console (F12)
2. Check for errors in terminal
3. Clear cache and reload (Ctrl+Shift+R)
4. Check .env file exists:
   ```bash
   cat frontend/.env
   ```

---

## 🐍 Backend Issues

### Issue 1: Port 5000 Already in Use

**Windows:**
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -i :5000
kill -9 <PID>
```

---

### Issue 2: Database Connection Error

**Error Message:**
```
sqlite3.OperationalError: unable to open database file
```

**Solution:**
```bash
cd backend
# Reset database
rm instance/app.db

# Or for PostgreSQL, check URL
echo $DATABASE_URL

# Create database if needed
# psql -U postgres
# CREATE DATABASE resume_analyzer;
```

---

### Issue 3: Import Error: Module Not Found

**Error Message:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
cd backend

# Activate virtual environment
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

---

### Issue 4: Spacy Model Not Found

**Error Message:**
```
OSError: [E050] Can't find model 'en_core_web_sm'
```

**Solution:**
```bash
cd backend
source venv/bin/activate
python -m spacy download en_core_web_sm
```

---

### Issue 5: JWT Secret Key Not Set

**Error Message:**
```
ValueError: JWT_SECRET_KEY is not set
```

**Solution:**
1. Create `.env` file in backend:
   ```bash
   cp .env.example backend/.env
   ```

2. Edit `backend/.env`:
   ```
   FLASK_ENV=development
   JWT_SECRET_KEY=your-secret-key-here-min-32-chars
   DATABASE_URL=sqlite:///app.db
   ```

3. Generate secure key:
   ```bash
   python -c "import os; print(os.urandom(32).hex())"
   ```

---

### Issue 6: 404 Not Found on API Endpoint

**Error Message:**
```
404 Not Found: The requested URL was not found on the server
```

**Steps:**
1. Verify endpoint spelling:
   ```bash
   curl http://localhost:5000/api/auth/register
   ```

2. Check routes registered:
   ```bash
   cd backend
   python
   >>> from app import create_app
   >>> app = create_app()
   >>> print([str(rule) for rule in app.url_map.iter_rules()])
   ```

3. Restart backend

---

### Issue 7: 405 Method Not Allowed

**Error Message:**
```
405 Method Not Allowed
```

**Solution:**
Check API documentation for correct HTTP method:
- GET: Retrieve data
- POST: Create/Analyze
- PUT: Update
- DELETE: Remove

---

## 📁 File Upload Issues

### Issue 1: File Upload Size Limit

**Error Message:**
```
413 Payload Too Large
```

**Limit:** 16MB (configurable)

**Solution:**
Increase in `backend/app/__init__.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024 * 1024  # 32MB
```

---

### Issue 2: Unsupported File Type

**Error Message:**
```
400 Bad Request: Unsupported file type
```

**Supported Types:**
- .pdf
- .docx
- .txt

**Solution:**
Convert file to supported format or check file extension.

---

### Issue 3: File Upload Fails Silently

**Debug:**
1. Check file size:
   ```bash
   ls -lh filename
   ```

2. Check server logs:
   ```bash
   # Watch backend terminal
   ```

3. Check browser console (F12) for error details

---

## 🗄️ Database Issues

### Issue 1: Database Locked Error

**Error Message:**
```
sqlite3.OperationalError: database is locked
```

**Cause:** Multiple simultaneous writes to SQLite

**Solution:**
1. For development, try:
   ```bash
   cd backend
   rm instance/app.db
   ```

2. For production, use PostgreSQL instead

---

### Issue 2: Table Already Exists

**Error Message:**
```
sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) table already exists
```

**Solution:**
```bash
cd backend
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.drop_all()
...     db.create_all()
```

---

### Issue 3: Foreign Key Constraint Failed

**Error Message:**
```
IntegrityError: FOREIGN KEY constraint failed
```

**Cause:** Trying to delete user with existing resumes

**Solution:**
1. Delete resumes first:
   ```sql
   DELETE FROM resumes WHERE user_id = 'user_id';
   DELETE FROM analyses WHERE user_id = 'user_id';
   ```

2. Then delete user

---

## 🔐 Authentication Issues

### Issue 1: Invalid Login Credentials

**Error Message:**
```
401 Unauthorized: Invalid credentials
```

**Debug:**
1. Check username spelled correctly
2. Verify password (case-sensitive)
3. Ensure user exists:
   ```bash
   # In database console
   SELECT * FROM user WHERE username='testuser';
   ```

---

### Issue 2: Token Expired

**Error Message:**
```
401 Unauthorized: Token has expired
```

**Solution:**
1. Login again
2. Token automatically stored in localStorage
3. Frontend auto-redirects to login on 401

---

### Issue 3: Cannot Register User

**Error Message:**
```
409 Conflict: Username already exists
```

**Solution:**
1. Use different username
2. Or delete existing user from database

**Error Message:**
```
400 Bad Request: Email already exists
```

**Solution:**
Use different email address

---

### Issue 4: Password Validation Fails

**Requirements:**
- Minimum 8 characters
- Cannot be empty
- Must match confirmation

**Error Message:**
```
400 Bad Request: Password too short
```

---

## 🐳 Docker Issues

### Issue 1: Container Won't Start

**Solution:**
```bash
# Check logs
docker-compose logs backend
docker-compose logs frontend

# Rebuild containers
docker-compose down
docker-compose up --build

# Or rebuild specific service
docker-compose up --build backend
```

---

### Issue 2: Port Already in Use

**Error Message:**
```
Error starting userland proxy: listen tcp4 0.0.0.0:5000
```

**Solution:**
```bash
# Find and stop container
docker ps
docker stop <container_id>

# Or change port in docker-compose.yml
# Change "5000:5000" to "5001:5000"
```

---

### Issue 3: Database Connection in Container

**Error:**
```
Can't connect to database
```

**Solution:**
1. Ensure database service started first:
   ```bash
   docker-compose up -d db
   sleep 10
   docker-compose up backend
   ```

2. Check DATABASE_URL in env:
   ```bash
   docker-compose exec backend env | grep DATABASE
   ```

---

### Issue 4: Container Out of Memory

**Error Message:**
```
Killed (Out of memory)
```

**Solution:**
Increase Docker memory limit or optimize code.

---

## 🔄 Resume Parsing Issues

### Issue 1: PDF Not Parsing Correctly

**Causes:**
- Image-based PDF (scanned)
- Encrypted PDF
- Corrupted file

**Solution:**
1. Try extracting with:
   ```bash
   pdftotext input.pdf
   ```

2. Or convert PDF to text before uploading

---

### Issue 2: Skills Not Detected

**Debug:**
Check extracted text:
```bash
python
>>> from app.services.resume_parser import ResumeParserService
>>> service = ResumeParserService()
>>> text = service._extract_pdf_text('resume.pdf')
>>> print(text)
```

**Solution:**
- Use standard skill names (Python, JavaScript, etc.)
- Spell skills correctly
- Place in SKILLS section

---

### Issue 3: Experience Not Parsed

**Causes:**
- Non-standard formatting
- Missing action verbs
- Poor structure

**Solution:**
Use standard resume format:
```
EXPERIENCE
Job Title at Company (Start - End)
- Action verb + responsibility
- Another accomplishment
```

---

## 📊 Analysis Scoring Issues

### Issue 1: Score Too Low/High

**Debug:**
Check scoring components:
- Skills Score
- Experience Score
- Education Score
- Formatting Score
- ATS Score

**Improve Score:**
1. Add more relevant skills
2. Use action verbs in experience
3. Include education
4. Clean formatting
5. Add keywords for ATS

---

### Issue 2: Missing Suggestions

**Debug:**
Check AI service:
```bash
OPENAI_API_KEY=your_key python wsgi.py
```

**Solution:**
1. Set API key in `.env`
2. Or use template suggestions (always available)

---

## 🌐 Network Issues

### Issue 1: Localhost Not Accessible

**Error:**
```
Can't reach http://localhost:3000
```

**Solutions:**
```bash
# Check if services running
curl http://localhost:3000
curl http://localhost:5000/api/auth/login

# Restart services
# Terminal 1
cd backend && python wsgi.py

# Terminal 2
cd frontend && npm start
```

---

### Issue 2: API Response Timeout

**Error:**
```
Request timeout
```

**Solution:**
1. Check backend is responding:
   ```bash
   curl http://localhost:5000/api/auth/login
   ```

2. Check network latency
3. Increase timeout in axios (if needed):
   ```javascript
   api.defaults.timeout = 30000; // 30 seconds
   ```

---

## 📝 Log File Locations

**Backend Logs:**
```
console output when running: python wsgi.py
Docker logs: docker-compose logs backend
```

**Frontend Logs:**
```
Browser console: F12 → Console tab
Terminal output when running: npm start
```

**Database Logs:**
```
PostgreSQL: /var/log/postgresql/
SQLite: None (in-process)
```

---

## 🔍 Debugging Tips

### 1. Check All Services Running
```bash
# Backend
curl -s http://localhost:5000/api/auth/login | head

# Frontend
curl -s http://localhost:3000 | head

# Database
psql -U postgres -d postgres -c "SELECT 1"
```

### 2. Enable Debug Mode
**Backend:**
```python
# In config.py
DEBUG = True
```

**Frontend:**
```bash
# In .env
REACT_APP_DEBUG=true
```

### 3. Inspect Network Requests
1. Open browser DevTools (F12)
2. Go to Network tab
3. Perform action
4. Check request/response details

### 4. Check Environment Variables
```bash
# Backend
cd backend && cat .env

# Frontend  
cd frontend && cat .env

# Docker
docker-compose config
```

### 5. Restart Everything
```bash
# Kill all services
pkill -f "python wsgi.py"
pkill -f "npm start"

# Clear cache
rm -rf frontend/node_modules/.cache
rm -rf backend/__pycache__

# Restart
cd backend && python wsgi.py
cd frontend && npm start
```

---

## 📞 Getting Help

**If issue persists:**

1. Check this guide thoroughly
2. Review [SETUP_DEPLOYMENT.md](./SETUP_DEPLOYMENT.md)
3. Check [API_DOCUMENTATION.md](./API_DOCUMENTATION.md)
4. Review [TESTING_GUIDE.md](./TESTING_GUIDE.md)
5. Check logs and error messages
6. Provide:
   - OS and version
   - Steps to reproduce
   - Error message
   - Log output
   - Screenshots

---

<div align="center">

**Problem Solved? Great! 🎉**

If not, please provide detailed error information

</div>
