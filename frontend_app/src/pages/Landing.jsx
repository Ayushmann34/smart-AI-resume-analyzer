import { Link } from 'react-router-dom'
import { Brain, FileText, Target, Sparkles, BarChart3, Shield, ArrowRight } from 'lucide-react'

export default function Landing({ user }) {
  const features = [
    { icon: <FileText size={24} />, title: 'Smart Resume Parsing', desc: 'Upload PDF or DOCX resumes and extract skills, education, and experience using advanced NLP.' },
    { icon: <Target size={24} />, title: 'AI-Powered Scoring', desc: 'Get a comprehensive resume score from 0-100 with section-wise breakdown and feedback.' },
    { icon: <Sparkles size={24} />, title: 'AI Suggestions', desc: 'Powered by Gemini AI for rewriting bullet points, keyword optimization, and ATS improvements.' },
    { icon: <BarChart3 size={24} />, title: 'Visual Analytics', desc: 'Interactive charts showing skill match percentage, score breakdown, and improvement areas.' },
    { icon: <Shield size={24} />, title: 'ATS Compatibility', desc: 'Check how well your resume performs with Applicant Tracking Systems used by top companies.' },
    { icon: <Brain size={24} />, title: 'Job Role Matching', desc: 'Compare your skills against 12+ job roles and identify missing skills with learning paths.' },
  ]

  return (
    <div className="landing">
      <nav className="landing-nav">
        <div className="logo">
          <div style={{ width: 32, height: 32, background: 'var(--gradient-primary)', borderRadius: 8, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <Brain size={18} color="white" />
          </div>
          ResumeAI
        </div>
        <div style={{ display: 'flex', gap: 12 }}>
          {user ? (
            <Link to="/dashboard" className="btn btn-primary btn-sm">Dashboard <ArrowRight size={16} /></Link>
          ) : (
            <>
              <Link to="/login" className="btn btn-secondary btn-sm">Log In</Link>
              <Link to="/signup" className="btn btn-primary btn-sm">Get Started</Link>
            </>
          )}
        </div>
      </nav>

      <section className="landing-hero">
        <h1 className="fade-in">
          Analyze Your Resume with <span className="gradient-text">AI Intelligence</span>
        </h1>
        <p className="fade-in" style={{ animationDelay: '0.15s' }}>
          Upload your resume, get instant AI-powered analysis, match with job roles, and receive personalized suggestions to land your dream job.
        </p>
        <div className="btn-group fade-in" style={{ animationDelay: '0.3s' }}>
          <Link to={user ? "/upload" : "/signup"} className="btn btn-primary btn-lg">
            Start Analyzing <ArrowRight size={18} />
          </Link>
          <Link to={user ? "/dashboard" : "/login"} className="btn btn-secondary btn-lg">
            {user ? 'Dashboard' : 'Sign In'}
          </Link>
        </div>
      </section>

      <section className="landing-features">
        <h2>Everything You Need to <span style={{ color: 'var(--accent-light)' }}>Perfect Your Resume</span></h2>
        <div className="features-grid">
          {features.map((f, i) => (
            <div key={i} className="feature-card fade-in" style={{ animationDelay: `${i * 0.1}s` }}>
              <div className="feature-icon">{f.icon}</div>
              <h3>{f.title}</h3>
              <p>{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      <footer style={{ textAlign: 'center', padding: '40px 20px', borderTop: '1px solid var(--border)', color: 'var(--text-muted)', fontSize: '0.85rem' }}>
        © 2026 ResumeAI — Built with AI-powered resume analysis technology
      </footer>
    </div>
  )
}
