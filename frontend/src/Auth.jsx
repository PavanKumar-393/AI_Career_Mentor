
import { useState } from 'react'
import { Sparkles, ArrowRight, Eye, EyeOff } from 'lucide-react'
import { loginUser, registerUser } from './api'
import './Auth.css'

function Auth({ onAuthenticated }) {
  const [isRegister, setIsRegister] = useState(false)
  const [showPassword, setShowPassword] = useState(false)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
 const [form, setForm] = useState({
  full_name: '',
  username: '',
  email: '',
  password: '',
})

  const handleChange = (event) => {
    setForm({
      ...form,
      [event.target.name]: event.target.value,
    })
  }

  const handleSubmit = async (event) => {
    event.preventDefault()
    setError('')
    setLoading(true)

    try {
      if (isRegister) {
        await registerUser(form)
      }

      const result = await loginUser({
        username: form.username.trim(),
        password: form.password,
      })

      onAuthenticated(result)
    } catch (err) {
      setError(err.message || 'Unable to authenticate. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const switchMode = () => {
    setIsRegister(!isRegister)
    setError('')
    setForm({
  full_name: '',
  username: '',
  email: '',
  password: '',
})
  }

  return (
    <main className="auth-page">
      <section className="auth-brand">
        <div className="auth-brand-mark">
          <Sparkles size={23} />
        </div>
        <span>CAREER MENTOR</span>
      </section>

      <section className="auth-card">
        <div className="auth-heading">
          <span className="auth-eyebrow">
            YOUR PERSONAL LEARNING SPACE
          </span>

          <h1>
            {isRegister ? 'Start your journey.' : 'Welcome back.'}
          </h1>

          <p>
            {isRegister
              ? 'Create your account and build a learning path around your career goals.'
              : 'Sign in to continue building your skills and moving towards your goals.'}
          </p>
        </div>

        <form onSubmit={handleSubmit} className="auth-form">
  {isRegister && (
    <label>
      Full name
      <input
        type="text"
        name="full_name"
        placeholder="Your full name"
        value={form.full_name}
        onChange={handleChange}
        required
      />
    </label>
  )}

 

  {/* Keep your remaining existing form fields below */}

          <label>
            Username
            <input
              type="text"
              name="username"
              placeholder="Enter your username"
              value={form.username}
              onChange={handleChange}
              required
              autoComplete="username"
            />
          </label>

          {isRegister && (
            <label>
              Email address
              <input
                type="email"
                name="email"
                placeholder="you@example.com"
                value={form.email}
                onChange={handleChange}
                required
              />
            </label>
          )}

          <label>
            Password
            <div className="auth-password-field">
              <input
                type={showPassword ? 'text' : 'password'}
                name="password"
                placeholder="Enter your password"
                value={form.password}
                onChange={handleChange}
                required
                autoComplete={isRegister ? 'new-password' : 'current-password'}
                minLength={isRegister ? 8 : undefined}
              />

              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                aria-label={showPassword ? 'Hide password' : 'Show password'}
              >
                {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
              </button>
            </div>
          </label>

          {error && (
            <div className="auth-error" role="alert">
              {error}
            </div>
          )}

          <button
            type="submit"
            className="auth-submit"
            disabled={loading}
          >
            {loading
              ? 'Please wait...'
              : isRegister
                ? 'Create account'
                : 'Sign in'}
            {!loading && <ArrowRight size={18} />}
          </button>
        </form>

        <div className="auth-switch">
          {isRegister
            ? 'Already have an account?'
            : "Don't have an account?"}

          <button type="button" onClick={switchMode}>
            {isRegister ? 'Sign in' : 'Create account'}
          </button>
        </div>
      </section>

      <footer className="auth-footer">
        Built around your goals. Designed for your growth.
      </footer>
    </main>
  )
}

export default Auth
