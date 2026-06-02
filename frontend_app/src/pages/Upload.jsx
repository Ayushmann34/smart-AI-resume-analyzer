import { useState, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import { useDropzone } from 'react-dropzone'
import { Upload as UploadIcon, FileText, CheckCircle, Loader, Briefcase } from 'lucide-react'
import { resume, analysis, jobs } from '../api'
import { useEffect } from 'react'

export default function Upload() {
  const [file, setFile] = useState(null)
  const [uploading, setUploading] = useState(false)
  const [analyzing, setAnalyzing] = useState(false)
  const [uploadResult, setUploadResult] = useState(null)
  const [jobRoles, setJobRoles] = useState([])
  const [selectedRole, setSelectedRole] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  useEffect(() => {
    jobs.roles().then(res => setJobRoles(res.data.roles)).catch(() => {})
  }, [])

  const onDrop = useCallback((accepted) => {
    if (accepted.length) {
      setFile(accepted[0])
      setError('')
      setUploadResult(null)
    }
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { 'application/pdf': ['.pdf'], 'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'] },
    maxFiles: 1,
    maxSize: 16 * 1024 * 1024,
  })

  const handleUpload = async () => {
    if (!file) return
    setUploading(true)
    setError('')
    try {
      const res = await resume.upload(file)
      setUploadResult(res.data)
    } catch (err) {
      setError(err.response?.data?.error || 'Upload failed')
    }
    setUploading(false)
  }

  const handleAnalyze = async () => {
    if (!uploadResult) return
    setAnalyzing(true)
    setError('')
    try {
      const res = await analysis.analyze(uploadResult.resume_id, selectedRole)
      navigate(`/results/${res.data.analysis_id}`)
    } catch (err) {
      setError(err.response?.data?.error || 'Analysis failed')
      setAnalyzing(false)
    }
  }

  return (
    <div className="fade-in">
      <div className="page-header">
        <h2>Upload Resume</h2>
        <p>Upload your resume for AI-powered analysis and feedback</p>
      </div>

      {error && <div className="error-msg">{error}</div>}

      {!uploadResult ? (
        <div className="card" style={{ maxWidth: 700, margin: '0 auto' }}>
          <div {...getRootProps()} className={`upload-zone ${isDragActive ? 'active' : ''}`}>
            <input {...getInputProps()} />
            <div className="icon"><UploadIcon size={48} /></div>
            {file ? (
              <>
                <h3><FileText size={18} style={{ display: 'inline', verticalAlign: 'middle', marginRight: 8 }} />{file.name}</h3>
                <p>{(file.size / 1024).toFixed(1)} KB • Ready to upload</p>
              </>
            ) : (
              <>
                <h3>Drag & drop your resume here</h3>
                <p>or click to browse • PDF, DOCX supported (max 16MB)</p>
              </>
            )}
          </div>

          {file && (
            <div style={{ textAlign: 'center', marginTop: 24 }}>
              <button onClick={handleUpload} className="btn btn-primary btn-lg" disabled={uploading}>
                {uploading ? <><Loader size={18} className="spinner-inline" /> Uploading...</> : <><UploadIcon size={18} /> Upload Resume</>}
              </button>
            </div>
          )}
        </div>
      ) : (
        <div className="card" style={{ maxWidth: 700, margin: '0 auto' }}>
          <div style={{ textAlign: 'center', marginBottom: 24 }}>
            <CheckCircle size={48} color="var(--success)" />
            <h3 style={{ marginTop: 12 }}>Resume Uploaded Successfully!</h3>
            <p style={{ color: 'var(--text-secondary)', marginTop: 4 }}>{uploadResult.filename} • {uploadResult.parsed.skills_count} skills detected</p>
          </div>

          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8, justifyContent: 'center', marginBottom: 24 }}>
            {uploadResult.parsed.skills.slice(0, 15).map((s, i) => (
              <span key={i} className="skill-tag neutral">{s}</span>
            ))}
            {uploadResult.parsed.skills.length > 15 && <span className="skill-tag neutral">+{uploadResult.parsed.skills.length - 15} more</span>}
          </div>

          <div className="form-group">
            <label><Briefcase size={16} style={{ display: 'inline', verticalAlign: 'middle', marginRight: 6 }} />Select Target Job Role (optional)</label>
            <select className="form-input" value={selectedRole} onChange={e => setSelectedRole(e.target.value)}>
              <option value="">General Analysis</option>
              {jobRoles.map(r => <option key={r.id} value={r.title}>{r.title} — {r.category}</option>)}
            </select>
          </div>

          <div style={{ textAlign: 'center' }}>
            <button onClick={handleAnalyze} className="btn btn-primary btn-lg" disabled={analyzing}>
              {analyzing ? <><Loader size={18} /> Analyzing...</> : '🚀 Analyze Resume'}
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
