import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import { BarChart, Bar, RadarChart, Radar, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Cell, PieChart, Pie, Tooltip } from 'recharts'
import { CheckCircle, XCircle, Lightbulb, TrendingUp, ArrowLeft, Sparkles } from 'lucide-react'
import { analysis as analysisApi } from '../api'

const COLORS = ['#6366f1', '#8b5cf6', '#22c55e', '#f59e0b', '#06b6d4', '#ec4899']

export default function Results() {
  const { id } = useParams()
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [tab, setTab] = useState('overview')

  useEffect(() => {
    analysisApi.get(id).then(res => { setData(res.data); setLoading(false) }).catch(() => setLoading(false))
  }, [id])

  if (loading) return <div className="loading-page"><div className="spinner"></div><p>Loading results...</p></div>
  if (!data) return <div className="empty-state"><h3>Analysis not found</h3><Link to="/dashboard" className="btn btn-primary" style={{ marginTop: 16 }}>Back to Dashboard</Link></div>

  const { scores, feedback, ai_suggestions, skills_found, skills_missing, ats_score, job_role } = data
  const radarData = [
    { subject: 'Skills', score: scores.skills },
    { subject: 'Experience', score: scores.experience },
    { subject: 'Education', score: scores.education },
    { subject: 'Projects', score: scores.projects },
    { subject: 'Formatting', score: scores.formatting },
  ]
  const barData = radarData.map((d, i) => ({ ...d, fill: COLORS[i] }))

  return (
    <div className="fade-in">
      <div className="page-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <div>
          <Link to="/dashboard" style={{ fontSize: '0.85rem', display: 'flex', alignItems: 'center', gap: 4, marginBottom: 8, color: 'var(--text-secondary)' }}><ArrowLeft size={16} /> Back</Link>
          <h2>Analysis Results</h2>
          <p>{data.filename} {job_role && `• ${job_role}`}</p>
        </div>
      </div>

      <div className="tabs">
        {['overview', 'skills', 'feedback', 'ai'].map(t => (
          <button key={t} className={`tab ${tab === t ? 'active' : ''}`} onClick={() => setTab(t)}>
            {t === 'overview' ? '📊 Overview' : t === 'skills' ? '🎯 Skills' : t === 'feedback' ? '💡 Feedback' : '✨ AI Suggestions'}
          </button>
        ))}
      </div>

      {tab === 'overview' && (
        <>
          <div className="stat-cards">
            <div className="stat-card">
              <div className="stat-icon purple"><TrendingUp size={24} /></div>
              <div className="stat-info"><h3>{scores.overall}</h3><p>Overall Score</p></div>
            </div>
            <div className="stat-card">
              <div className="stat-icon blue"><TrendingUp size={24} /></div>
              <div className="stat-info"><h3>{ats_score}</h3><p>ATS Score</p></div>
            </div>
            <div className="stat-card">
              <div className="stat-icon green"><CheckCircle size={24} /></div>
              <div className="stat-info"><h3>{skills_found.length}</h3><p>Skills Found</p></div>
            </div>
            <div className="stat-card">
              <div className="stat-icon yellow"><XCircle size={24} /></div>
              <div className="stat-info"><h3>{skills_missing.length}</h3><p>Skills Missing</p></div>
            </div>
          </div>

          <div className="grid-2">
            <div className="card">
              <div className="section-title">Score Breakdown</div>
              <ResponsiveContainer width="100%" height={280}>
                <BarChart data={barData} layout="vertical" margin={{ left: 20 }}>
                  <Tooltip contentStyle={{ background: '#1a1f35', border: '1px solid #334155', borderRadius: 8, color: '#f1f5f9' }} />
                  <Bar dataKey="score" radius={[0, 6, 6, 0]} barSize={20}>
                    {barData.map((_, i) => <Cell key={i} fill={COLORS[i]} />)}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
              {barData.map((d, i) => (
                <div key={i} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '8px 0', borderBottom: '1px solid var(--border)' }}>
                  <span style={{ fontSize: '0.85rem', display: 'flex', alignItems: 'center', gap: 8 }}>
                    <span style={{ width: 10, height: 10, borderRadius: '50%', background: COLORS[i], display: 'inline-block' }}></span>
                    {d.subject}
                  </span>
                  <span style={{ fontWeight: 600 }}>{d.score}/100</span>
                </div>
              ))}
            </div>

            <div className="card">
              <div className="section-title">Radar Analysis</div>
              <ResponsiveContainer width="100%" height={300}>
                <RadarChart data={radarData}>
                  <PolarGrid stroke="#334155" />
                  <PolarAngleAxis dataKey="subject" tick={{ fill: '#94a3b8', fontSize: 12 }} />
                  <PolarRadiusAxis domain={[0, 100]} tick={false} axisLine={false} />
                  <Radar dataKey="score" stroke="#6366f1" fill="#6366f1" fillOpacity={0.25} strokeWidth={2} />
                </RadarChart>
              </ResponsiveContainer>
            </div>
          </div>
        </>
      )}

      {tab === 'skills' && (
        <div className="grid-2">
          <div className="card">
            <div className="section-title"><CheckCircle size={18} color="var(--success)" /> Matched Skills ({skills_found.length})</div>
            <div className="skill-tags">{skills_found.map((s, i) => <span key={i} className="skill-tag match">✅ {s}</span>)}</div>
          </div>
          <div className="card">
            <div className="section-title"><XCircle size={18} color="var(--danger)" /> Missing Skills ({skills_missing.length})</div>
            {skills_missing.length > 0 ? (
              <div className="skill-tags">{skills_missing.map((s, i) => <span key={i} className="skill-tag missing">❌ {s}</span>)}</div>
            ) : (
              <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>Select a job role during analysis to see missing skills</p>
            )}
          </div>
        </div>
      )}

      {tab === 'feedback' && (
        <div className="grid-2">
          <div className="card">
            <div className="section-title"><CheckCircle size={18} color="var(--success)" /> Strengths</div>
            <div className="feedback-list">
              {feedback.strengths?.map((s, i) => (
                <div key={i} className="feedback-item"><span className="icon" style={{ color: 'var(--success)' }}>✅</span>{s}</div>
              ))}
            </div>
          </div>
          <div className="card">
            <div className="section-title"><Lightbulb size={18} color="var(--warning)" /> Improvements</div>
            <div className="feedback-list">
              {feedback.improvements?.map((s, i) => (
                <div key={i} className="feedback-item"><span className="icon" style={{ color: 'var(--warning)' }}>⚠️</span>{s}</div>
              ))}
            </div>
          </div>
          <div className="card" style={{ gridColumn: '1 / -1' }}>
            <div className="section-title"><Lightbulb size={18} color="var(--info)" /> Pro Tips</div>
            <div className="feedback-list">
              {feedback.tips?.map((s, i) => (
                <div key={i} className="feedback-item"><span className="icon" style={{ color: 'var(--info)' }}>💡</span>{s}</div>
              ))}
            </div>
          </div>
        </div>
      )}

      {tab === 'ai' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
          {ai_suggestions.summary_suggestion && (
            <div className="card">
              <div className="section-title"><Sparkles size={18} color="var(--accent-light)" /> Suggested Professional Summary</div>
              <p style={{ fontSize: '0.95rem', lineHeight: 1.7, color: 'var(--text-secondary)', background: 'var(--bg-input)', padding: 20, borderRadius: 'var(--radius-sm)' }}>{ai_suggestions.summary_suggestion}</p>
            </div>
          )}
          <div className="grid-2">
            <div className="card">
              <div className="section-title">📝 Improved Bullet Points</div>
              <div className="feedback-list">
                {ai_suggestions.bullet_points?.map((s, i) => (
                  <div key={i} className="feedback-item"><span className="icon">•</span>{s}</div>
                ))}
              </div>
            </div>
            <div className="card">
              <div className="section-title">🔑 ATS Keywords to Add</div>
              <div className="skill-tags" style={{ marginBottom: 16 }}>
                {ai_suggestions.keywords?.map((k, i) => <span key={i} className="skill-tag neutral">{k}</span>)}
              </div>
              <div className="section-title" style={{ marginTop: 16 }}>🎯 ATS Optimization Tips</div>
              <div className="feedback-list">
                {ai_suggestions.ats_tips?.map((s, i) => (
                  <div key={i} className="feedback-item"><span className="icon" style={{ color: 'var(--accent-light)' }}>→</span>{s}</div>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
