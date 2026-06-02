# AI Resume Analyzer - Setup & Deployment Guide

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (for containerized deployment)
- PostgreSQL 15+ (for production)

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

4. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run development server:**
   ```bash
   python wsgi.py
   ```
   Server runs at http://localhost:5000

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Create .env file:**
   ```bash
   echo "REACT_APP_API_URL=http://localhost:5000/api" > .env
   ```

4. **Start development server:**
   ```bash
   npm start
   ```
   Application runs at http://localhost:3000

## Docker Deployment

### Development with Docker Compose

```bash
# Build and start all services
docker-compose up --build

# Stop services
docker-compose down
```

Services will be available at:
- Frontend: http://localhost
- Backend API: http://localhost:5000
- PostgreSQL: localhost:5432

### Production Deployment

#### Option 1: Render.com

**Backend Deployment:**
1. Push code to GitHub
2. Create new Web Service on Render
3. Connect GitHub repository
4. Set environment variables
5. Deploy

**Frontend Deployment:**
1. Build React app: `npm run build`
2. Deploy to Vercel or Netlify
3. Configure API URL in environment

#### Option 2: AWS

**Backend (EC2 + RDS):**
1. Launch EC2 instance (Ubuntu 22.04)
2. Install dependencies:
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv postgresql-client
   ```
3. Clone repository and setup virtual environment
4. Use RDS for PostgreSQL database
5. Configure security groups and environment variables
6. Use Gunicorn + Nginx

**Frontend (CloudFront + S3):**
1. Build React app
2. Upload to S3 bucket
3. Setup CloudFront distribution
4. Configure CORS and SSL

#### Option 3: Heroku (Legacy)

```bash
# Install Heroku CLI
heroku login

# Create app
heroku create your-app-name

# Set environment variables
heroku config:set JWT_SECRET_KEY=your_secret_key

# Deploy
git push heroku main
```

#### Option 4: Self-Hosted (Linux Server)

1. **SSH into server:**
   ```bash
   ssh user@your_server_ip
   ```

2. **Install dependencies:**
   ```bash
   sudo apt update
   sudo apt install python3-pip nodejs npm postgresql postgresql-contrib nginx
   ```

3. **Setup backend:**
   ```bash
   git clone your_repo
   cd Smart-AI-Resume-Analyzer-main/backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Create systemd service for backend:**
   ```bash
   sudo nano /etc/systemd/system/resume-api.service
   ```
   Add:
   ```
   [Unit]
   Description=AI Resume Analyzer API
   After=network.target

   [Service]
   User=your_user
   WorkingDirectory=/home/your_user/Smart-AI-Resume-Analyzer-main/backend
   ExecStart=/home/your_user/Smart-AI-Resume-Analyzer-main/backend/venv/bin/gunicorn --workers 4 --bind 127.0.0.1:5000 wsgi:app
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

5. **Configure Nginx as reverse proxy:**
   ```bash
   sudo nano /etc/nginx/sites-available/resume-analyzer
   ```
   Add:
   ```nginx
   upstream api {
       server 127.0.0.1:5000;
   }

   server {
       listen 80;
       server_name your_domain.com;

       location /api/ {
           proxy_pass http://api/api/;
           proxy_set_header Host $host;
       }

       location / {
           proxy_pass http://frontend;
       }
   }
   ```

6. **Setup SSL with Let's Encrypt:**
   ```bash
   sudo apt install certbot python3-certbot-nginx
   sudo certbot --nginx -d your_domain.com
   ```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update profile
- `POST /api/auth/change-password` - Change password

### Resume Management
- `POST /api/resume/upload` - Upload resume
- `GET /api/resume/list` - List user's resumes
- `GET /api/resume/{id}` - Get resume details
- `DELETE /api/resume/{id}` - Delete resume
- `PUT /api/resume/{id}/archive` - Archive resume

### Analysis
- `POST /api/analysis/analyze` - Analyze resume
- `GET /api/analysis/list` - List analyses
- `GET /api/analysis/{id}` - Get analysis details
- `GET /api/analysis/resume/{resumeId}` - Get analyses for resume

### Job Matching
- `GET /api/jobs/titles` - Get job titles
- `GET /api/jobs/skills/{jobTitle}` - Get job skills
- `POST /api/jobs/matching` - Match skills
- `POST /api/jobs/recommendations` - Get learning paths
- `POST /api/jobs/search` - Find matching jobs

## Environment Variables

### Backend
```
FLASK_ENV=production
DATABASE_URL=postgresql://user:password@host/dbname
JWT_SECRET_KEY=your_secure_secret
OPENAI_API_KEY=optional
GEMINI_API_KEY=optional
FRONTEND_URL=your_frontend_url
```

### Frontend
```
REACT_APP_API_URL=your_api_url
```

## Database Setup

### PostgreSQL (Production)

```sql
-- Create database
CREATE DATABASE resume_analyzer;

-- Connect to database
\c resume_analyzer;

-- Tables will be created automatically by Flask-SQLAlchemy
-- Or run: python -c "from app import create_app; app = create_app(); app.app_context().push(); from app import db; db.create_all()"
```

## Features Implemented

✅ User Authentication (JWT)
✅ Resume Upload & Parsing (PDF, DOCX, TXT)
✅ Resume Analysis with scores
✅ Job Skill Matching
✅ AI Suggestions (integrated but optional)
✅ PDF Report Generation
✅ Responsive UI with Tailwind CSS
✅ Real-time Score Visualization
✅ ATS Optimization Score
✅ Learning Path Recommendations
✅ Secure API with token validation

## Troubleshooting

### Backend Issues

**ImportError with spacy:**
```bash
python -m spacy download en_core_web_sm
```

**Database errors:**
- Check DATABASE_URL in .env
- Ensure PostgreSQL is running
- Run migrations if needed

**Port already in use:**
```bash
# Linux/Mac: Find and kill process
lsof -ti:5000 | xargs kill -9

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Frontend Issues

**npm install fails:**
```bash
rm -rf node_modules package-lock.json
npm install
```

**API connection errors:**
- Check REACT_APP_API_URL in .env
- Ensure backend is running
- Check CORS configuration

## Security Recommendations

1. **Change all default secrets** in production
2. **Use HTTPS** - Install SSL certificates
3. **Enable CORS** only for your domain
4. **Validate file uploads** - Check file types and sizes
5. **Rate limiting** - Implement request throttling
6. **Database credentials** - Use strong passwords
7. **API authentication** - Validate JWT tokens
8. **Environment variables** - Never commit .env files
9. **HTTPS only** - Configure secure cookies
10. **Input validation** - Sanitize user inputs

## Performance Optimization

1. **Database indexing** - Index frequently queried fields
2. **Caching** - Implement Redis for frequently accessed data
3. **CDN** - Use CloudFront for static assets
4. **Compression** - Enable gzip compression
5. **Pagination** - Implement for large result sets
6. **Lazy loading** - Load images and components on demand

## Support & Documentation

- API Documentation: `/api/health`
- GitHub Issues: Report bugs and feature requests
- Documentation: Check README.md for detailed guides

## License

MIT License - See LICENSE file for details
