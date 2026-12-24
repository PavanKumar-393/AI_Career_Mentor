
import { useEffect, useState } from 'react'
import {
  LayoutDashboard,
  Target,
  MessageCircle,
  Settings,
  Sun,
  Moon,
  Bell,
  ChevronDown,
  ChevronRight,
  Code2,
  Database,
  Globe,
  ArrowUpRight,
  Menu,
  X,
  Sparkles,
  LogOut,
} from 'lucide-react'

import './App.css'
import Auth from './Auth'
import {
  getCurrentUser,
  logoutUser,
  getUserProfile,
} from './api'

import Mentor from './Mentor'
import Profile from './Profile'
import SkillAssessment from './SkillAssessment'

const navigation = [
  { label: 'Overview', icon: LayoutDashboard },
  { label: 'Skill Assessment', icon: Target },
  { label: 'AI Mentor', icon: MessageCircle },
]

const skillIcons = {
  Python: Code2,
  Django: Database,
  React: Globe,
  SQL: Database,
  HTML: Globe,
  CSS: Globe,
  JavaScript: Code2,
  Git: Code2,
  GitHub: Code2,
}

function App() {
  const [theme, setTheme] = useState(() => {
    return localStorage.getItem('career-mentor-theme') || 'light'
  })

  const [activePage, setActivePage] = useState('Overview')
  const [sidebarOpen, setSidebarOpen] = useState(false)

  const [authTokens, setAuthTokens] = useState(() => {
    const access = localStorage.getItem('career-mentor-access')
    const refresh = localStorage.getItem('career-mentor-refresh')

    return access && refresh ? { access, refresh } : null
  })

  const [user, setUser] = useState(null)
  const [learnerProfile, setLearnerProfile] = useState(null)

  // Load learner profile
  useEffect(() => {
    let isMounted = true

    setLearnerProfile(null)

    if (!authTokens) return

    getUserProfile()
      .then((profileData) => {
        if (isMounted) {
          setLearnerProfile(profileData)
        }
      })
      .catch((error) => {
        if (isMounted) {
          console.error('Failed to load learner profile:', error)
        }
      })

    return () => {
      isMounted = false
    }
  }, [authTokens])

  // Load authenticated user
  useEffect(() => {
    if (!authTokens) {
      setUser(null)
      return
    }

    let isMounted = true

    getCurrentUser()
      .then((userData) => {
        if (isMounted) {
          setUser(userData)
        }
      })
      .catch((error) => {
        console.error('Failed to load user profile:', error)
      })

    return () => {
      isMounted = false
    }
  }, [authTokens])

  // Handle authentication
  const handleAuthenticated = (tokens) => {
    localStorage.setItem('career-mentor-access', tokens.access)
    localStorage.setItem('career-mentor-refresh', tokens.refresh)

    setAuthTokens({
      access: tokens.access,
      refresh: tokens.refresh,
    })
  }

  // Handle logout
  const handleLogout = async () => {
    try {
      await logoutUser(authTokens.access, authTokens.refresh)
    } catch (error) {
      console.error('Logout request failed:', error)
    } finally {
      localStorage.removeItem('career-mentor-access')
      localStorage.removeItem('career-mentor-refresh')
      setAuthTokens(null)
      setUser(null)
      setLearnerProfile(null)
      setActivePage('Overview')
    }
  }

  // Theme management
  useEffect(() => {
    document.documentElement.dataset.theme = theme
    localStorage.setItem('career-mentor-theme', theme)
  }, [theme])

  // Handle expired authentication
  useEffect(() => {
    const handleAuthExpired = () => {
      localStorage.removeItem('career-mentor-access')
      localStorage.removeItem('career-mentor-refresh')
      setAuthTokens(null)
      setUser(null)
      setLearnerProfile(null)
      setActivePage('Overview')
    }

    window.addEventListener('auth-expired', handleAuthExpired)

    return () => {
      window.removeEventListener('auth-expired', handleAuthExpired)
    }
  }, [])

  const toggleTheme = () => {
    setTheme((current) =>
      current === 'light' ? 'dark' : 'light'
    )
  }

  // Build skills from saved learner profile
  const learnerSkills = (
    learnerProfile?.technical_skills || []
  ).map((name) => ({
    name,
    proficiency:
      learnerProfile?.skill_proficiency?.[name.toLowerCase()] ||
      learnerProfile?.skill_proficiency?.[name] ||
      'Not specified',
    icon: skillIcons[name] || Code2,
  }))

  if (!authTokens) {
    return <Auth onAuthenticated={handleAuthenticated} />
  }

  const initials = (user?.full_name || user?.username || 'L')
    .split(' ')
    .map((word) => word[0])
    .join('')
    .slice(0, 2)
    .toUpperCase()

  return (
    <div className="app-shell">

      <aside className={`sidebar ${sidebarOpen ? 'sidebar-open' : ''}`}>

        <div className="brand">
          <div className="brand-mark">
            <Sparkles size={21} />
          </div>

          <div>
            <h2>Career Mentor</h2>
            <span>PERSONAL CAREER SPACE</span>
          </div>

          <button
            className="mobile-close icon-button"
            onClick={() => setSidebarOpen(false)}
            aria-label="Close menu"
          >
            <X size={19} />
          </button>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <nav className="navigation">
          {navigation.map(({ label, icon: Icon }) => (
            <button
              key={label}
              className={`nav-item ${activePage === label ? 'active' : ''}`}
              onClick={() => {
                setActivePage(label)
                setSidebarOpen(false)
              }}
            >
              <Icon size={19} strokeWidth={1.8} />
              <span>{label}</span>
              {label === 'AI Mentor' && <span className="nav-dot" />}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">

          <div className="workspace-label">PREFERENCES</div>

          <button
            className={`nav-item ${activePage === 'Settings' ? 'active' : ''}`}
            onClick={() => {
              setActivePage('Settings')
              setSidebarOpen(false)
            }}
          >
            <Settings size={19} strokeWidth={1.8} />
            <span>Settings</span>
          </button>

          <div className="profile-card">
            <div className="avatar">
              {initials}
            </div>

            <div className="profile-info">
              <strong>
                {user?.full_name || user?.username || 'Learner'}
              </strong>
              <span>
                {learnerProfile?.target_role || 'Software Developer'}
              </span>
            </div>

            <ChevronDown size={16} />
          </div>

          <button
            className="nav-item logout-item"
            onClick={handleLogout}
          >
            <LogOut size={19} strokeWidth={1.8} />
            <span>Logout</span>
          </button>

        </div>
      </aside>

      {sidebarOpen && (
        <button
          className="sidebar-overlay"
          onClick={() => setSidebarOpen(false)}
          aria-label="Close sidebar"
        />
      )}

      <main className="main-content">

        <header className="topbar">

          <div className="topbar-left">
            <button
              className="mobile-menu icon-button"
              onClick={() => setSidebarOpen(true)}
              aria-label="Open menu"
            >
              <Menu size={21} />
            </button>

            <div className="breadcrumb">
              Workspace <ChevronRight size={14} />
              <strong>{activePage}</strong>
            </div>
          </div>

          <div className="topbar-actions">
            <span className="system-status">
              <span /> Your career space
            </span>

            <button
              className="icon-button theme-toggle"
              onClick={toggleTheme}
              aria-label="Toggle theme"
              title="Toggle theme"
            >
              {theme === 'light' ? (
                <Moon size={19} />
              ) : (
                <Sun size={19} />
              )}
            </button>

            <button
              className="icon-button notification-button"
              aria-label="Notifications"
            >
              <Bell size={19} />
              <i />
            </button>

            <div className="top-avatar">
              {initials}
            </div>
          </div>
        </header>

        <div className="dashboard">

          {activePage === 'AI Mentor' ? (

            <Mentor />

          ) : activePage === 'Settings' ? (

            <Profile onProfileUpdated={setLearnerProfile} />

          ) : activePage === 'Skill Assessment' ? (

            <SkillAssessment />

          ) : (

            <>

              {/* Smooth AI Mentor announcement */}
              <style>{`
                .career-mentor-marquee {
                  width: 100%;
                  overflow: hidden;
                  margin: 0 0 22px;
                  padding: 13px 0;
                  border: 1px solid var(--border-color, rgba(128, 128, 128, 0.22));
                  border-radius: 14px;
                  background: var(--surface, rgba(128, 128, 128, 0.07));
                  color: inherit;
                }

                .career-mentor-marquee-track {
                  display: flex;
                  width: max-content;
                  animation: careerMentorScroll 28s linear infinite;
                  will-change: transform;
                }

                .career-mentor-marquee:hover .career-mentor-marquee-track {
                  animation-play-state: paused;
                }

                .career-mentor-marquee-group {
                  display: flex;
                  flex: 0 0 auto;
                  align-items: center;
                  gap: 34px;
                  padding-right: 34px;
                  white-space: nowrap;
                }

                .career-mentor-marquee-item {
                  display: inline-flex;
                  align-items: center;
                  gap: 10px;
                  font-size: 13px;
                  font-weight: 600;
                  letter-spacing: 0.01em;
                }

                .career-mentor-marquee-star {
                  opacity: 0.7;
                  font-size: 16px;
                }

                @keyframes careerMentorScroll {
                  from { transform: translateX(0); }
                  to { transform: translateX(-50%); }
                }

                @media (prefers-reduced-motion: reduce) {
                  .career-mentor-marquee-track {
                    animation: none;
                    width: 100%;
                  }
                  .career-mentor-marquee-group[aria-hidden="true"] {
                    display: none;
                  }
                }
              `}</style>

              <section
                className="career-mentor-marquee"
                aria-label="Career Mentor learning tips"
              >
                <div className="career-mentor-marquee-track">
                  <div className="career-mentor-marquee-group">
                    <span className="career-mentor-marquee-item">
                      <Sparkles size={16} /> Use AI Chat Mentor for a smarter learning experience
                    </span>
                    <span className="career-mentor-marquee-item">
                      <span className="career-mentor-marquee-star">✦</span> Get personalized technical guidance
                    </span>
                    <span className="career-mentor-marquee-item">
                      <span className="career-mentor-marquee-star">✦</span> Discover and improve your skill gaps
                    </span>
                    <span className="career-mentor-marquee-item">
                      <span className="career-mentor-marquee-star">✦</span> Keep learning, keep growing
                    </span>
                  </div>
                  <div className="career-mentor-marquee-group" aria-hidden="true">
                    <span className="career-mentor-marquee-item">
                      <Sparkles size={16} /> Use AI Chat Mentor for a smarter learning experience
                    </span>
                    <span className="career-mentor-marquee-item">
                      <span className="career-mentor-marquee-star">✦</span> Get personalized technical guidance
                    </span>
                    <span className="career-mentor-marquee-item">
                      <span className="career-mentor-marquee-star">✦</span> Discover and improve your skill gaps
                    </span>
                    <span className="career-mentor-marquee-item">
                      <span className="career-mentor-marquee-star">✦</span> Keep learning, keep growing
                    </span>
                  </div>
                </div>
              </section>

              {/* Welcome section */}
              <section className="welcome-section">
                <div>
                  <div className="eyebrow">
                    YOUR PERSONAL CAREER DASHBOARD
                  </div>

                  <h1>
                    Good to see you, {
                      user?.full_name?.split(' ')[0] ||
                      user?.username ||
                      'Learner'
                    }
                    <span>✦</span>
                  </h1>

                  <p>
                    Build your skills, explore your potential,
                    and take the next step in your career.
                  </p>
                </div>

                <button
                  className="date-button"
                  onClick={() => setActivePage('Settings')}
                >
                  <Settings size={16} />
                  Your profile
                </button>
              </section>

              {/* Career goal */}
              <section className="goal-banner">
                <div className="goal-icon">
                  <Target size={23} />
                </div>

                <div className="goal-copy">
                  <span>YOUR CURRENT CAREER GOAL</span>
                  <h3>
                    {learnerProfile?.target_role || 'Set your career goal'}
                  </h3>
                  <p>
                    Your career direction, powered by personalized AI guidance.
                  </p>
                </div>

                <button
                  className="banner-arrow"
                  onClick={() => setActivePage('Settings')}
                  aria-label="Edit career goal"
                >
                  <ArrowUpRight size={20} />
                </button>
              </section>

              {/* Skills and AI Mentor */}
              <section className="content-grid overview-main-grid">

                {/* Skill development */}
                <article className="panel skills-panel">

                  <div className="panel-heading">
                    <div>
                      <h3>Your technical skills</h3>
                      <p>Your current technical skill profile</p>
                    </div>

                    <button
                      className="text-button"
                      onClick={() => setActivePage('Settings')}
                    >
                      View all <ArrowUpRight size={15} />
                    </button>
                  </div>

                  <div className="skill-list">
                    {learnerSkills.length > 0 ? (
                      learnerSkills.map(({ name, proficiency, icon: Icon }) => (
                        <div className="skill-row" key={name}>
                          <div className="skill-symbol">
                            <Icon size={18} />
                          </div>

                          <div className="skill-details">
                            <div className="skill-heading">
                              <strong>{name}</strong>

                              <span>
                                {proficiency === 'comfortable'
                                  ? 'Comfortable'
                                  : proficiency === 'learning'
                                    ? 'Currently learning'
                                    : proficiency === 'not_started'
                                      ? 'Not started'
                                      : proficiency}
                              </span>
                            </div>
                          </div>
                        </div>
                      ))
                    ) : (
                      <p>
                        Add your technical skills in Settings to see them here.
                      </p>
                    )}
                  </div>

                  <div className="skill-footer">
                    <span>Based on your saved profile</span>

                    <button
                      className="text-button"
                      onClick={() => setActivePage('Settings')}
                    >
                      Update skills <ArrowUpRight size={15} />
                    </button>
                  </div>

                </article>

                {/* AI Mentor */}
                <article className="panel mentor-panel">

                  <div className="mentor-label">
                    <Sparkles size={15} />
                    YOUR AI CAREER COMPANION
                  </div>

                  <h3>What's your next career move?</h3>

                  <p>
                    Get personalized career guidance, explore technical
                    concepts, identify skill gaps, and prepare for your
                    professional journey.
                  </p>

                  <button
                    className="mentor-button"
                    onClick={() => setActivePage('AI Mentor')}
                  >
                    Chat with your mentor <ArrowUpRight size={17} />
                  </button>

                  <div className="mentor-decoration">
                    <MessageCircle size={62} strokeWidth={1} />
                  </div>

                </article>

              </section>

              {/* Skill Assessment shortcut */}
              <section className="panel assessment-shortcut">
                <div className="panel-heading">
                  <div>
                    <h3>Evaluate your technical skills</h3>
                    <p>
                      Test your knowledge and discover areas
                      where you can improve.
                    </p>
                  </div>

                  <button
                    className="text-button"
                    onClick={() => setActivePage('Skill Assessment')}
                  >
                    Start assessment <ArrowUpRight size={15} />
                  </button>
                </div>
              </section>

              {/* Footer */}
              <footer className="dashboard-footer">
                <span>
                  Career Mentor <span>·</span> Your career, your journey.
                </span>
                <span>Keep growing. Keep moving forward.</span>
              </footer>

            </>
          )}

        </div>
      </main>
    </div>
  )
}

export default App


