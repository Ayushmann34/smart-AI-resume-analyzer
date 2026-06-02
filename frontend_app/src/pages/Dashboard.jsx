import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { FileText, TrendingUp, Target, Upload, ArrowRight } from 'lucide-react'
import { auth, analysis } from '../api'

export default function Dashboard() {
  const [stats, setStats] = useState({ resumes_uploaded: 0, analyses_completed: 0, average_score: 0 })
  const [recent, setRecent] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const load = async () => {
      try {
        const [profileRes, historyRes] = await Promise.all([auth.me(), analysis.history()])
        setStats(profileRes.data.stats)
        setRecent(historyRes.data.analyses.slice(0, 5))
      } catch (err) { console.error(err) }
      setLoading(false)
    }
    load()
  }, [])

  if (loading) return <div className="loading-page"><div className="spinner"></div><p>Loading dashboard...</p></div>

  return (
    <div className="fade-in">
      <div className="page-header">
        <h2>Dashboard</h2>
        <p>Overview of your resume analysis activity</p>
      </div>

      <div className="stat-cards">
        <div className="stat-card">
          <div className="stat-icon purple"><FileText size={24} /></div>
          <div className="stat-info">
            <h3>{stats.resumes_uploaded}</h3>
            <p>Resumes Uploaded</p>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon green"><TrendingUp size={24} /></div>
          <div className="stat-info">
            <h3>{stats.analyses_completed}</h3>
            <p>Analyses Completed</p>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon yellow"><Target size={24} /></div>
          <div className="stat-info">
            <h3>{stats.average_score || 0}</h3>
            <p>Average Score</p>
          </div>
        </div>
      </div>

      <div className="grid-2">
        <div className="card">
          <div className="section-title">Quick Actions</div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
            <Link to="/upload" className="btn btn-primary"><Upload size={18} /> Upload & Analyze Resume</Link>
            <Link to="/job-match" className="btn btn-secondary"><Target size={18} /> Match with Job Roles</Link>
            <Link to="/history" className="btn btn-secondary"><FileText size={18} /> View Analysis History</Link>
          </div>
        </div>

        <div className="card">
          <div className="section-title">Recent Analyses</div>
          {recent.length === 0 ? (
            <div className="empty-state">
              <div className="icon">📄</div>
              <h3>No analyses yet</h3>
              <p>Upload a resume to get started</p>
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
              {recent.map(a => (
                <Link key={a.id} to={`/results/${a.id}`} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '12px 16px', background: 'var(--bg-input)', borderRadius: 'var(--radius-sm)', transition: 'var(--transition)' }}>
                  <div>
                    <div style={{ fontSize: '0.9rem', fontWeight: 500 }}>{a.filename}</div>
                    <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{a.job_role || 'General'} • {new Date(a.analyzed_at).toLocaleDateString()}</div>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                    <span className={`score-badge ${a.overall_score >= 70 ? 'high' : a.overall_score >= 45 ? 'mid' : 'low'}`}>{a.overall_score}/100</span>
                    <ArrowRight size={16} color="var(--text-muted)" />
                  </div>
                </Link>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
