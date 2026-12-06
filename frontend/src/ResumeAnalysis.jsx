import { useRef, useState } from 'react'

export default function ResumeAnalysis() {
  const [fileName, setFileName] = useState('')
  const [isDragging, setIsDragging] = useState(false)
  const fileInputRef = useRef(null)

  function chooseFile(file) {
    if (!file) return

    const isPdf = file.type === 'application/pdf' || file.name.toLowerCase().endsWith('.pdf')
    const isDocx = file.name.toLowerCase().endsWith('.docx')

    if (!isPdf && !isDocx) {
      alert('Please select a PDF or DOCX resume.')
      return
    }

    setFileName(file.name)
  }

  return (
    <section className="resume-page">
      <div className="resume-intro">
        <p className="eyebrow">GET CAREER-READY</p>
        <h1>Resume Analysis</h1>
        <p className="subheading">
          Upload your resume to see how it matches your career goals and discover areas to improve.
        </p>
      </div>

      <div className="resume-layout">
        <section className="panel upload-panel">
          <div className="panel-heading">
            <div>
              <p className="eyebrow">YOUR RESUME</p>
              <h2>Upload your document</h2>
            </div>
          </div>

          <button
            type="button"
            className={`upload-dropzone ${isDragging ? 'dragging' : ''}`}
            onClick={() => fileInputRef.current?.click()}
            onDragOver={(event) => {
              event.preventDefault()
              setIsDragging(true)
            }}
            onDragLeave={() => setIsDragging(false)}
            onDrop={(event) => {
              event.preventDefault()
              setIsDragging(false)
              chooseFile(event.dataTransfer.files?.[0])
            }}
          >
            <span className="upload-symbol">↑</span>
            <strong>Drag and drop your resume here</strong>
            <span className="upload-hint">or click to browse files</span>
            <span className="upload-format">PDF or DOCX · Max 10 MB</span>
          </button>

          <input
            ref={fileInputRef}
            className="visually-hidden"
            type="file"
            accept=".pdf,.docx,application/pdf"
            onChange={(event) => chooseFile(event.target.files?.[0])}
          />

          {fileName && (
            <div className="selected-file">
              <span className="file-icon">▤</span>
              <span className="selected-file-name">{fileName}</span>
              <button type="button" onClick={() => setFileName('')} aria-label="Remove selected file">×</button>
            </div>
          )}

          <button
            type="button"
            className="primary-button analyze-button"
            disabled={!fileName}
            onClick={() => alert('File selection works. Resume analysis will be connected to the backend later.')}
          >
            Analyze my resume <span>→</span>
          </button>

          <p className="privacy-note">Your resume is used for your preparation and is not displayed publicly.</p>
        </section>

        <aside className="panel resume-tips">
          <div className="tips-icon">✦</div>
          <h2>What you’ll get</h2>
          <p>Understand your resume and find practical ways to strengthen it.</p>
          <ul>
            <li><span>✓</span> Resume score and section feedback</li>
            <li><span>✓</span> Skills identified from your resume</li>
            <li><span>✓</span> Suggestions for improvement</li>
            <li><span>✓</span> Skills to focus on next</li>
          </ul>
        </aside>
      </div>

      <section className="panel resume-empty-state">
        <div className="empty-state-icon">▤</div>
        <h2>Your analysis will appear here</h2>
        <p>Choose a resume above to get started. Your results will be shown in this area.</p>
      </section>
    </section>
  )
}