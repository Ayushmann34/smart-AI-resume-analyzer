# AI Resume Analyzer - Full Stack Web Application

<div align="center">

![AI Resume Analyzer](https://img.shields.io/badge/AI%20Resume-Analyzer-blue)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

**An intelligent, AI-powered web application that analyzes resumes, provides personalized feedback, and matches skills with job requirements.**

[Features](#features) • [Tech Stack](#tech-stack) • [Quick Start](#quick-start) • [Deployment](#deployment) • [Documentation](#documentation)

</div>

## 🎯 Features

### ✅ Core Features Implemented

- **User Authentication**
  - Secure JWT-based authentication
  - User registration and login
  - Profile management
  - Password change functionality

- **Resume Management**
  - Upload resumes in PDF, DOCX, or TXT format
  - Automatic resume parsing and data extraction
  - Resume archiving and deletion
  - View resume history

- **AI-Powered Resume Analysis**
  - Overall resume score (0-100)
  - Section-wise analysis (Skills, Experience, Education, Formatting)
  - ATS (Applicant Tracking System) compatibility scoring
  - Strengths identification
  - Improvement suggestions
  - Keyword recommendations

- **Job Role Matching**
  - Browse 13+ job titles
  - Match your skills with job requirements
  - Identify matching and missing skills
  - Skill gap analysis
  - Job recommendations based on skills
  - Learning paths for missing skills

- **Dashboard & Analytics**
  - User dashboard with overview cards
  - Resume analytics
  - Score tracking
  - Recent activity feed
  - Quick action buttons

- **Visualizations**
  - Score breakdown charts
  - Skill match percentage pie charts
  - Bar charts for skill distribution
  - Interactive data visualizations

- **AI Suggestions** (Optional)
  - Professional summary suggestions
  - Bullet point improvements
  - Keyword optimization
  - General improvement tips

- **Responsive Design**
  - Mobile-first responsive UI
  - Modern Tailwind CSS styling
  - Smooth animations and transitions
  - Sidebar navigation
  - Clean, intuitive interface

## 💡 Tech Stack

### Frontend
- **React 18** - UI library
- **Tailwind CSS** - Styling framework
- **React Router v6** - Client-side routing
- **Axios** - HTTP client
- **Recharts** - Data visualization
- **React Icons** - Icon library

### Backend
- **Python 3.11** - Programming language
- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM
- **Flask-JWT-Extended** - JWT authentication
- **Flask-CORS** - CORS handling
- **PyPDF2** - PDF parsing
- **python-docx** - DOCX parsing
- **Spacy** - NLP processing
- **Scikit-learn** - ML utilities

### Database
- **SQLite** - Development
- **PostgreSQL** - Production

### DevOps & Deployment
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration
- **Nginx** - Reverse proxy
- **Gunicorn** - WSGI server
- **Vercel/Netlify** - Frontend hosting
- **Render/AWS/Heroku** - Backend hosting

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Git

### Option 1: Local Development

**Backend Setup:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
cp .env.example .env
python wsgi.py
```

**Frontend Setup (in new terminal):**
```bash
cd frontend
npm install
npm start
```

Access the application at http://localhost:3000

### Option 2: Docker Deployment

```bash
# Build and start all services
docker-compose up --build

# The application will be available at http://localhost
```

## 📊 API Endpoints

### Authentication
```
POST   /api/auth/register              - Register new user
POST   /api/auth/login                 - Login user
GET    /api/auth/profile               - Get user profile
PUT    /api/auth/profile               - Update profile
POST   /api/auth/change-password       - Change password
```

### Resume Management
```
POST   /api/resume/upload              - Upload resume
GET    /api/resume/list                - List resumes
GET    /api/resume/{id}                - Get resume details
DELETE /api/resume/{id}                - Delete resume
PUT    /api/resume/{id}/archive        - Archive resume
```

### Analysis
```
POST   /api/analysis/analyze           - Analyze resume
GET    /api/analysis/list              - List analyses
GET    /api/analysis/{id}              - Get analysis details
GET    /api/analysis/resume/{id}       - Get analyses for resume
```

### Job Matching
```
GET    /api/jobs/titles                - Get job titles
GET    /api/jobs/skills/{title}        - Get job skills
POST   /api/jobs/matching              - Match skills
POST   /api/jobs/recommendations       - Get learning paths
POST   /api/jobs/search                - Find matching jobs
```

## 📁 Project Structure

```
Smart-AI-Resume-Analyzer/
├── backend/
│   ├── app/
│   │   ├── models/           # Database models
│   │   ├── routes/           # API endpoints
│   │   ├── services/         # Business logic
│   │   ├── utils/            # Utility functions
│   │   └── __init__.py       # Flask app factory
│   ├── wsgi.py               # Application entry point
│   ├── config.py             # Configuration
│   ├── requirements.txt      # Python dependencies
│   └── .env.example          # Environment variables template
│
├── frontend/
│   ├── public/               # Static files
│   ├── src/
│   │   ├── components/       # Reusable components
│   │   ├── pages/            # Page components
│   │   ├── context/          # Context API
│   │   ├── utils/            # Utility functions
│   │   ├── hooks/            # Custom hooks
│   │   ├── App.jsx           # Main app component
│   │   ├── index.jsx         # Entry point
│   │   └── index.css         # Global styles
│   ├── package.json          # Node dependencies
│   ├── tailwind.config.js    # Tailwind configuration
│   └── .env.example          # Environment variables template
│
├── docker-compose.yml        # Docker Compose configuration
├── Dockerfile.backend        # Backend Docker image
├── Dockerfile.frontend       # Frontend Docker image
├── nginx.conf                # Nginx configuration
├── SETUP_DEPLOYMENT.md       # Detailed setup & deployment guide
└── README.md                 # This file
```

## 🔐 Security Features

- ✅ JWT-based authentication with secure tokens
- ✅ Password hashing with Werkzeug
- ✅ CORS configuration with allowed origins
- ✅ Environment variable protection
- ✅ SQL injection prevention with SQLAlchemy ORM
- ✅ File upload validation
- ✅ HTTPS ready configuration
- ✅ Secure cookie settings
- ✅ Input validation and sanitization
- ✅ Rate limiting ready

## 📈 Resume Analysis Features

### Scores Calculated
- **Overall Score**: Weighted average of all components
- **Skills Score**: Quality and quantity of technical skills
- **Experience Score**: Work history and descriptions
- **Education Score**: Educational qualifications
- **Formatting Score**: Structure and presentation
- **ATS Score**: Compatibility with applicant tracking systems

### Analysis Components
- ✅ Contact information validation
- ✅ Professional summary presence
- ✅ Action verb usage in descriptions
- ✅ Skill diversity and technical depth
- ✅ Education level assessment
- ✅ Formatting consistency
- ✅ ATS keyword optimization

## 🎓 Job Role Database

Includes 13+ job titles with pre-defined skill requirements:
- Software Developer
- Senior Software Engineer
- Full Stack Developer
- Frontend Developer
- Backend Developer
- Data Scientist
- Data Analyst
- DevOps Engineer
- Cloud Architect
- QA Engineer
- Product Manager
- UI/UX Designer
- Mobile Developer

## 🌟 Bonus Features

- 📊 Interactive charts and visualizations
- 📱 Fully responsive design
- 🎨 Modern UI with Tailwind CSS
- 🔄 Real-time analysis results
- 💾 Resume history tracking
- 🎯 Job recommendations
- 📚 Learning path suggestions
- 🔍 ATS optimization checker
- 🎓 Skill gap identification

## 📖 Documentation

For detailed setup and deployment instructions, see [SETUP_DEPLOYMENT.md](./SETUP_DEPLOYMENT.md)

### Key Guides
- [Local Development Setup](./SETUP_DEPLOYMENT.md#quick-start)
- [Docker Deployment](./SETUP_DEPLOYMENT.md#docker-deployment)
- [Production Deployment](./SETUP_DEPLOYMENT.md#production-deployment)
- [API Documentation](./SETUP_DEPLOYMENT.md#api-endpoints)
- [Environment Variables](./SETUP_DEPLOYMENT.md#environment-variables)
- [Troubleshooting](./SETUP_DEPLOYMENT.md#troubleshooting)

## 🚀 Deployment Options

### Quick Deploy

**Backend:**
- [Render.com](https://render.com/) - Free tier available
- [Heroku](https://www.heroku.com/) - Platform as a service
- [AWS EC2](https://aws.amazon.com/ec2/) - Virtual machine
- [DigitalOcean](https://www.digitalocean.com/) - Cloud platform

**Frontend:**
- [Vercel](https://vercel.com/) - Optimized for React
- [Netlify](https://www.netlify.com/) - Easy deployment
- [AWS S3 + CloudFront](https://aws.amazon.com/s3/) - CDN delivery
- [GitHub Pages](https://pages.github.com/) - Static hosting

See detailed deployment guides in [SETUP_DEPLOYMENT.md](./SETUP_DEPLOYMENT.md#deployment-options)

## 🔧 Configuration

### Backend (.env)
```
FLASK_ENV=development
DATABASE_URL=sqlite:///resume_analyzer.db
JWT_SECRET_KEY=your_secret_key
OPENAI_API_KEY=optional
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:5000/api
```

## 📝 API Usage Examples

### Register & Login
```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"john","email":"john@example.com","password":"secure"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"john","password":"secure"}'
```

### Upload Resume
```bash
curl -X POST http://localhost:5000/api/resume/upload \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@resume.pdf"
```

### Analyze Resume
```bash
curl -X POST http://localhost:5000/api/analysis/analyze \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"resume_id":"xxx","job_title":"Software Developer"}'
```

## 🎨 UI Preview

The application features:
- Clean, modern dashboard
- Intuitive navigation
- Real-time score visualization
- Interactive charts and graphs
- Mobile-responsive design
- Dark and light mode ready

## 🐛 Known Limitations

- Resume parsing works best with standard formatting
- AI suggestions require valid OpenAI/Gemini API keys
- File size limited to 16MB
- Supported formats: PDF, DOCX, TXT

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

## 🆘 Support

- Create an issue for bug reports
- Check [SETUP_DEPLOYMENT.md](./SETUP_DEPLOYMENT.md#troubleshooting) for common issues
- Review API documentation for integration help

## 🎯 Future Enhancements

- [ ] Dark mode toggle
- [ ] Export to PDF reports
- [ ] LinkedIn integration
- [ ] Cover letter generator
- [ ] Interview preparation tips
- [ ] Salary prediction
- [ ] Real-time job market insights
- [ ] Resume templates
- [ ] Collaborative resume building
- [ ] Mobile app
- [ ] Advanced ML models
- [ ] Multi-language support

## 👨‍💻 Author

**AI Resume Analyzer** - An open-source project for job seekers and professionals

---

<div align="center">

**Made with ❤️ to help you succeed in your career**

[⬆ Back to Top](#ai-resume-analyzer---full-stack-web-application)

</div>
