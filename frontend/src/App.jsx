import { useState } from 'react'
import ResumeAnalysis from './ResumeAnalysis'
import './App.css'

const navItems = [
  { icon: '▦', label: 'Dashboard' },
  { icon: '▤', label: 'Resume Analysis' },
  { icon: '◷', label: 'Mock Interviews' },
  { icon: '▥', label: 'Performance' },
  { icon: '✦', label: 'Recommendations' },
]

const activities = [
  {
    icon: '▤',
    title: 'Resume analysis completed',
    detail: 'Your resume score is ready',
    time: 'Today',
  },
  {
    icon: '◷',
    title: 'Mock interview completed',
    detail: 'Frontend Developer · 15 min',
    time: 'Yesterday',
  },
  {
    icon: '✦',
    title: 'New skills recommended',
    detail: 'Based on your career goal',
    time: '2 days ago',
  },
]

function App() {
  const [activePage, setActivePage] = useState('Dashboard')

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <a
          className="brand"
          href="#"
          onClick={(event) => {
            event.preventDefault()
            setActivePage('Dashboard')
          }}
        >
          <span className="brand-mark">D</span>
          <span>
            DISHA<span className="brand-dot">.</span>
          </span>
        </a>

        <div className="nav-label">MENU</div>

        <nav className="main-nav" aria-label="Main navigation">
          {navItems.map((item) => (
            <button
              className={`nav-item ${
                activePage === item.label ? 'active' : ''
              }`}
              key={item.label}
              onClick={() => setActivePage(item.label)}
            >
              <span className="nav-icon" aria-hidden="true">
                {item.icon}
              </span>
              <span>{item.label}</span>
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="help-card">
            <div className="help-icon">?</div>
            <strong>Need a hand?</strong>
            <p>We’re here to help you prepare.</p>
            <button
              onClick={() => alert('Help center will be added soon.')}
            >
              Visit help center ↗
            </button>
          </div>

          <button
            className="profile-button"
            onClick={() => alert('Profile settings will be added soon.')}
          >
            <span className="avatar">S</span>
            <span className="profile-copy">
              <strong>Student</strong>
              <small>Final-year student</small>
            </span>
            <span className="profile-menu">•••</span>
          </button>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> {activePage}
          </div>

          <div className="topbar-actions">
            <label className="search-box">
              <span aria-hidden="true">⌕</span>
              <input
                type="search"
                placeholder="Search anything..."
                aria-label="Search"
              />
              <kbd>⌘ K</kbd>
            </label>

            <button
              className="icon-button notification-button"
              aria-label="Notifications"
            >
              ♧<span className="notification-dot" />
            </button>
          </div>
        </header>

        <div className="page-content">
          {activePage === 'Resume Analysis' ? (
            <ResumeAnalysis />
          ) : (
            <>
              <section className="welcome-row">
                <div>
                  <p className="eyebrow">YOUR CAREER JOURNEY</p>
                  <h1>
                    {activePage === 'Dashboard'
                      ? 'Welcome back, Student!'
                      : activePage}
                  </h1>
                  <p className="subheading">
                    {activePage === 'Dashboard'
                      ? 'Ready to take the next step toward your dream career?'
                      : `Your ${activePage.toLowerCase()} workspace.`}
                  </p>
                </div>

                <button
                  className="primary-button"
                  onClick={() => setActivePage('Mock Interviews')}
                >
                  <span>＋</span> Start a mock interview
                </button>
              </section>

              <section className="stats-grid" aria-label="Your progress">
                <article className="stat-card">
                  <div className="stat-top">
                    <span className="stat-icon purple">◷</span>
                    <span className="stat-change">+2 this week</span>
                  </div>
                  <p className="stat-label">Interviews completed</p>
                  <div className="stat-value">
                    12 <span>/ 20</span>
                  </div>
                  <div className="progress-track">
                    <span style={{ width: '60%' }} />
                  </div>
                </article>

                <article className="stat-card">
                  <div className="stat-top">
                    <span className="stat-icon blue">▤</span>
                    <span className="stat-change">+8% this week</span>
                  </div>
                  <p className="stat-label">Resume score</p>
                  <div className="stat-value">
                    78<span>/100</span>
                  </div>
                  <div className="progress-track">
                    <span style={{ width: '78%' }} />
                  </div>
                </article>

                <article className="stat-card">
                  <div className="stat-top">
                    <span className="stat-icon orange">✦</span>
                    <span className="stat-neutral">Keep going</span>
                  </div>
                  <p className="stat-label">Skills to improve</p>
                  <div className="stat-value">
                    4 <span>skills</span>
                  </div>
                  <p className="stat-footnote">
                    Your personalized skill roadmap
                  </p>
                </article>
              </section>

              <section className="dashboard-grid">
                <article className="panel interview-panel">
                  <div className="panel-heading">
                    <div>
                      <p className="eyebrow">PICK UP WHERE YOU LEFT OFF</p>
                      <h2>Your next practice</h2>
                    </div>
                    <span className="pill">Recommended</span>
                  </div>

                  <div className="practice-content">
                    <div className="practice-art">
                      <span>✧</span>
                      <span className="art-orbit orbit-one" />
                      <span className="art-orbit orbit-two" />
                    </div>

                    <div className="practice-copy">
                      <span className="practice-tag">
                        TECHNICAL · BEGINNER
                      </span>
                      <h3>Frontend Developer</h3>
                      <p>
                        Practice common questions and build confidence one
                        answer at a time.
                      </p>
                      <div className="practice-meta">
                        <span>◷ 15–20 min</span>
                        <span>• 8 questions</span>
                      </div>
                      <button
                        className="secondary-button"
                        onClick={() => setActivePage('Mock Interviews')}
                      >
                        Continue practice <span>→</span>
                      </button>
                    </div>
                  </div>
                </article>

                <article className="panel readiness-panel">
                  <div className="panel-heading">
                    <div>
                      <p className="eyebrow">YOUR PROGRESS</p>
                      <h2>Interview readiness</h2>
                    </div>
                    <button
                      className="more-button"
                      aria-label="More readiness options"
                    >
                      •••
                    </button>
                  </div>

                  <div className="readiness-content">
                    <div className="score-ring">
                      <div>
                        <strong>
                          68<span>%</span>
                        </strong>
                        <small>Ready</small>
                      </div>
                    </div>

                    <div className="readiness-copy">
                      <strong>You’re making progress!</strong>
                      <p>
                        Keep practicing to strengthen your interview skills.
                      </p>
                      <button
                        className="text-button"
                        onClick={() => setActivePage('Performance')}
                      >
                        View performance →
                      </button>
                    </div>
                  </div>

                  <div className="readiness-legend">
                    <span>
                      <i className="legend-purple" /> Completed
                    </span>
                    <span>
                      <i className="legend-light" /> To go
                    </span>
                  </div>
                </article>
              </section>

              <section className="panel activity-panel">
                <div className="panel-heading">
                  <div>
                    <p className="eyebrow">STAY ON TRACK</p>
                    <h2>Recent activity</h2>
                  </div>
                  <button
                    className="text-button"
                    onClick={() => setActivePage('Performance')}
                  >
                    View all activity →
                  </button>
                </div>

                <div className="activity-list">
                  {activities.map((activity) => (
                    <div className="activity-row" key={activity.title}>
                      <span className="activity-icon">{activity.icon}</span>
                      <div className="activity-copy">
                        <strong>{activity.title}</strong>
                        <small>{activity.detail}</small>
                      </div>
                      <time>{activity.time}</time>
                      <span className="activity-arrow">›</span>
                    </div>
                  ))}
                </div>
              </section>

              <footer className="page-footer">
                DISHA · Your personal interview preparation companion
              </footer>
            </>
          )}
        </div>
      </main>
    </div>
  )
}

export default App