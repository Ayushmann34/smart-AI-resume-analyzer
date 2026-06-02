import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { analysis } from '../api'
import { FileText, ArrowRight } from 'lucide-react'

export default function History() {
  const [analyses, setAnalyses] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    analysis.history().then(res => { setAnalyses(res.data.analyses); setLoading(false) }).catch(() => setLoading(false))
  }, [])

  if (loading) return <div className="loading-page"><div className="spinner"></div></div>

  return (
    <div className="fade-in">
      <div className="page-header">
        <h2>Analysis History</h2>
        <p>Review your past resume analyses</p>
      </div>

      {analyses.length === 0 ? (
        <div className="card">
          <div className="empty-state">
            <div className="icon">📋</div>
            <h3>No analyses yet</h3>
            <p>Upload and analyze a resume to see your history</p>
            <Link to="/upload" className="btn btn-primary" style={{ marginTop: 16 }}>Upload Resume</Link>
          </div>
        </div>
      ) : (
        <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
          <table className="history-table">
            <thead>
              <tr>
                <th>Resume</th>
                <th>Job Role</th>
                <th>Score</th>
                <th>ATS</th>
                <th>Date</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {analyses.map(a => (
                <tr key={a.id}>
                  <td><FileText size={14} style={{ display: 'inline', verticalAlign: 'middle', marginRight: 6 }} />{a.filename}</td>
                  <td>{a.job_role || 'General'}</td>
                  <td><span className={`score-badge ${a.overall_score >= 70 ? 'high' : a.overall_score >= 45 ? 'mid' : 'low'}`}>{a.overall_score}</span></td>
                  <td><span className={`score-badge ${a.ats_score >= 70 ? 'high' : a.ats_score >= 45 ? 'mid' : 'low'}`}>{a.ats_score}</span></td>
                  <td style={{ color: 'var(--text-muted)' }}>{new Date(a.analyzed_at).toLocaleDateString()}</td>
                  <td><Link to={`/results/${a.id}`} className="btn btn-secondary btn-sm"><ArrowRight size={14} /></Link></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}
