import { useState, useEffect } from 'react'
import { User, Save } from 'lucide-react'
import { auth } from '../api'

export default function Profile({ user, setUser }) {
  const [name, setName] = useState(user?.name || '')
  const [stats, setStats] = useState({})
  const [saving, setSaving] = useState(false)
  const [message, setMessage] = useState('')

  useEffect(() => {
    auth.me().then(res => setStats(res.data.stats)).catch(() => {})
  }, [])

  const handleSave = async () => {
    setSaving(true)
    setMessage('')
    try {
      await auth.updateProfile({ name })
      const updated = { ...user, name }
      localStorage.setItem('user', JSON.stringify(updated))
      setUser(updated)
      setMessage('Profile updated successfully!')
    } catch (err) {
      setMessage('Failed to update profile')
    }
    setSaving(false)
  }

  return (
    <div className="fade-in">
      <div className="page-header">
        <h2>Profile</h2>
        <p>Manage your account settings</p>
      </div>

      <div className="grid-2">
        <div className="card">
          <div style={{ textAlign: 'center', marginBottom: 24 }}>
            <div style={{ width: 80, height: 80, borderRadius: '50%', background: 'var(--gradient-primary)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '2rem', fontWeight: 700, margin: '0 auto 12px' }}>
              {user?.name?.[0]?.toUpperCase() || 'U'}
            </div>
            <h3>{user?.name}</h3>
            <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>{user?.email}</p>
          </div>

          {message && <div style={{ padding: '10px 16px', borderRadius: 'var(--radius-sm)', background: message.includes('success') ? 'var(--success-bg)' : 'var(--danger-bg)', color: message.includes('success') ? 'var(--success)' : 'var(--danger)', fontSize: '0.85rem', marginBottom: 16 }}>{message}</div>}

          <div className="form-group">
            <label>Full Name</label>
            <input type="text" className="form-input" value={name} onChange={e => setName(e.target.value)} />
          </div>
          <div className="form-group">
            <label>Email</label>
            <input type="email" className="form-input" value={user?.email || ''} disabled style={{ opacity: 0.6 }} />
          </div>
          <button onClick={handleSave} className="btn btn-primary" disabled={saving} style={{ width: '100%' }}>
            <Save size={18} /> {saving ? 'Saving...' : 'Save Changes'}
          </button>
        </div>

        <div className="card">
          <div className="section-title"><User size={18} /> Account Statistics</div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {[
              { label: 'Resumes Uploaded', value: stats.resumes_uploaded || 0 },
              { label: 'Analyses Completed', value: stats.analyses_completed || 0 },
              { label: 'Average Score', value: stats.average_score || 0 },
            ].map((s, i) => (
              <div key={i} style={{ display: 'flex', justifyContent: 'space-between', padding: '14px 16px', background: 'var(--bg-input)', borderRadius: 'var(--radius-sm)' }}>
                <span style={{ color: 'var(--text-secondary)' }}>{s.label}</span>
                <span style={{ fontWeight: 700, fontSize: '1.1rem' }}>{s.value}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
