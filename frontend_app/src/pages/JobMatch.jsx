import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Briefcase, CheckCircle, XCircle, Upload } from 'lucide-react'
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from 'recharts'
import { jobs, resume as resumeApi, analysis } from '../api'

export default function JobMatch() {
  const [roles, setRoles] = useState([])
  const [resumes, setResumes] = useState([])
  const [selectedRole, setSelectedRole] = useState('')
  const [selectedResume, setSelectedResume] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [pageLoading, setPageLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    Promise.all([jobs.roles(), resumeApi.list()])
      .then(([r, res]) => { setRoles(r.data.roles); setResumes(res.data.resumes) })
      .catch(() => {})
      .finally(() => setPageLoading(false))
  }, [])

  const handleMatch = async () => {
    if (!selectedResume || !selectedRole) return
    setLoading(true)
    try {
      const res = await analysis.analyze(selectedResume, selectedRole)
      setResult(res.data)
    } catch (err) { console.error(err) }
    setLoading(false)
  }

  if (pageLoading) return <div className="loading-page"><div className="spinner"></div></div>

  const pieData = result ? [
    { name: 'Matched', value: result.job_match.matching_required.length + result.job_match.matching_preferred.length },
    { name: 'Missing', value: result.job_match.missing_required.length + result.job_match.missing_preferred.length },
  ] : []

  return (
    <div className="fade-in">
      <div className="page-header">
        <h2>Job Role Matching</h2>
        <p>Compare your resume skills against specific job requirements</p>
      </div>

      <div className="card" style={{ maxWidth: 700, margin: '0 auto 32px' }}>
        {resumes.length === 0 ? (
          <div className="empty-state">
            <div className="icon">📄</div>
            <h3>No resumes uploaded</h3>
            <p>Upload a resume first to match with job roles</p>
            <button onClick={() => navigate('/upload')} className="btn btn-primary" style={{ marginTop: 16 }}><Upload size={18} /> Upload Resume</button>
          </div>
        ) : (
          <>
            <div className="form-group">
              <label>Select Resume</label>
              <select className="form-input" value={selectedResume} onChange={e => setSelectedResume(e.target.value)}>
                <option value="">Choose a resume...</option>
                {resumes.map(r => <option key={r.id} value={r.id}>{r.filename}</option>)}
              </select>
            </div>
            <div className="form-group">
              <label>Select Target Job Role</label>
              <select className="form-input" value={selectedRole} onChange={e => setSelectedRole(e.target.value)}>
                <option value="">Choose a role...</option>
                {roles.map(r => <option key={r.id} value={r.title}>{r.title} — {r.category}</option>)}
              </select>
            </div>
            <button onClick={handleMatch} className="btn btn-primary" disabled={!selectedResume || !selectedRole || loading} style={{ width: '100%' }}>
              {loading ? 'Analyzing...' : '🎯 Match Skills'}
            </button>
          </>
        )}
      </div>

      {result && result.job_match && (
        <div className="fade-in">
          <div className="stat-cards">
            <div className="stat-card">
              <div className="stat-icon purple"><Briefcase size={24} /></div>
              <div className="stat-info"><h3>{result.job_match.match_percentage}%</h3><p>Match Score</p></div>
            </div>
            <div className="stat-card">
              <div className="stat-icon green"><CheckCircle size={24} /></div>
              <div className="stat-info"><h3>{result.job_match.matching_required.length + result.job_match.matching_preferred.length}</h3><p>Skills Matched</p></div>
            </div>
            <div className="stat-card">
              <div className="stat-icon yellow"><XCircle size={24} /></div>
              <div className="stat-info"><h3>{result.job_match.missing_required.length + result.job_match.missing_preferred.length}</h3><p>Skills to Learn</p></div>
            </div>
          </div>

          <div className="grid-2">
            <div className="card">
              <div className="section-title">Skill Match Breakdown</div>
              <ResponsiveContainer width="100%" height={250}>
                <PieChart>
                  <Pie data={pieData} cx="50%" cy="50%" innerRadius={60} outerRadius={90} dataKey="value" label={({ name, value }) => `${name}: ${value}`}>
                    <Cell fill="#22c55e" />
                    <Cell fill="#ef4444" />
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>
            <div className="card">
              <div className="section-title"><CheckCircle size={16} color="var(--success)" /> Matching Skills</div>
              <div className="skill-tags" style={{ marginBottom: 16 }}>
                {[...result.job_match.matching_required, ...result.job_match.matching_preferred].map((s, i) => <span key={i} className="skill-tag match">✅ {s}</span>)}
              </div>
              <div className="section-title" style={{ marginTop: 16 }}><XCircle size={16} color="var(--danger)" /> Missing Skills</div>
              <div className="skill-tags">
                {[...result.job_match.missing_required.map(s => ({ s, req: true })), ...result.job_match.missing_preferred.map(s => ({ s, req: false }))].map((item, i) => (
                  <span key={i} className="skill-tag missing">❌ {item.s}{item.req ? ' *' : ''}</span>
                ))}
              </div>
              <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginTop: 12 }}>* = Required skill</p>
            </div>
          </div>

          <div style={{ textAlign: 'center', marginTop: 24 }}>
            <button onClick={() => navigate(`/results/${result.analysis_id}`)} className="btn btn-primary">View Full Analysis →</button>
          </div>
        </div>
      )}
    </div>
  )
}
