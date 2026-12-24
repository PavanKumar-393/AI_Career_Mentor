
import { useEffect, useState } from 'react'
import { getUserProfile, updateUserProfile } from './api'
import { Save, UserRound, LoaderCircle, Plus, X } from 'lucide-react'

function Profile({ onProfileUpdated }) {
 const [profile, setProfile] = useState({
  full_name: '',
  target_role: '',
  target_role_uri: '',
  experience_level: 'beginner',
  learning_goal: '',
  technical_skills: '',
  skill_proficiency: {},
  daily_learning_hours: '2.0',
})

  const [newSkill, setNewSkill] = useState('')
  const [careerResults, setCareerResults] = useState([])
const [careerLoading, setCareerLoading] = useState(false)
const [showCareerResults, setShowCareerResults] = useState(false)
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  // Convert saved skills into an array
  const skillList = profile.technical_skills
    .split(',')
    .map((skill) => skill.trim())
    .filter(Boolean)

  useEffect(() => {
    let isMounted = true

    getUserProfile()
      .then((data) => {
        if (isMounted) {
          setProfile({
  full_name: data.full_name || '',
  target_role: data.target_role || '',
  target_role_uri: data.target_role_uri || '',
  experience_level: data.experience_level || 'beginner',
  learning_goal: data.learning_goal || '',
  technical_skills: (data.technical_skills || []).join(', '),
  skill_proficiency: data.skill_proficiency || {},
  daily_learning_hours: String(
    data.daily_learning_hours ?? '2.0'
  ),
})
        }
      })
      .catch((err) => {
        if (isMounted) setError(err.message)
      })
      .finally(() => {
        if (isMounted) setLoading(false)
      })

    return () => {
      isMounted = false
    }
  }, [])

  const searchCareers = async (query) => {
  if (!query.trim()) {
    setCareerResults([])
    return
  }

  setCareerLoading(true)

  try {
    const token = localStorage.getItem('career-mentor-access')

    const response = await fetch(
      `http://127.0.0.1:8000/api/careers/search/?q=${encodeURIComponent(query)}`,
      {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      }
    )

    const data = await response.json()
    setCareerResults(data.occupations || [])
    setShowCareerResults(true)
  } catch (error) {
    setCareerResults([])
  } finally {
    setCareerLoading(false)
  }
}

  const handleChange = (e) => {
    const { name, value } = e.target

    setProfile((prev) => ({
      ...prev,
      [name]: value,
    }))

    setSuccess('')
  }

  // Add a new technical skill
  const handleAddSkill = () => {
    const skill = newSkill.trim()

    if (!skill) return

    const alreadyExists = skillList.some(
      (existingSkill) =>
        existingSkill.toLowerCase() === skill.toLowerCase()
    )

    if (alreadyExists) {
      setError('This skill is already added.')
      return
    }

    setProfile((prev) => ({
      ...prev,
      technical_skills: [
        ...prev.technical_skills
          .split(',')
          .map((item) => item.trim())
          .filter(Boolean),
        skill,
      ].join(', '),
    }))

    setNewSkill('')
    setError('')
    setSuccess('')
  }

  // Remove an existing technical skill
  const handleRemoveSkill = (skillToRemove) => {
    setProfile((prev) => ({
      ...prev,
      technical_skills: prev.technical_skills
        .split(',')
        .map((skill) => skill.trim())
        .filter(
          (skill) =>
            skill && skill.toLowerCase() !== skillToRemove.toLowerCase()
        )
        .join(', '),
    }))

    setError('')
    setSuccess('')
  }

  // Update the proficiency level of an individual skill
  const handleProficiencyChange = (skill, value) => {
    setProfile((prev) => ({
      ...prev,
      skill_proficiency: {
        ...prev.skill_proficiency,
        [skill]: value,
      },
    }))

    setSuccess('')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()

    setSaving(true)
    setError('')
    setSuccess('')

    try {
      const skills = skillList

      // Keep proficiency data only for skills currently listed
      const filteredProficiency = Object.fromEntries(
        Object.entries(profile.skill_proficiency || {}).filter(
          ([skill]) => skills.includes(skill)
        )
      )

      const updatedProfile = await updateUserProfile({
        ...profile,
        technical_skills: skills,
        skill_proficiency: filteredProficiency,
        daily_learning_hours: Number(profile.daily_learning_hours),
      })

      const normalizedProfile = {
        ...updatedProfile,
        technical_skills: updatedProfile.technical_skills || [],
        skill_proficiency: updatedProfile.skill_proficiency || {},
      }

      setProfile({
        ...normalizedProfile,
        technical_skills: normalizedProfile.technical_skills.join(', '),
        daily_learning_hours: String(
          normalizedProfile.daily_learning_hours ?? '2.0'
        ),
      })

      // Update the Overview immediately
      if (onProfileUpdated) {
        onProfileUpdated(normalizedProfile)
      }

      setSuccess('Your learning profile has been saved successfully.')
    } catch (err) {
      setError(err.message || 'Unable to save your profile.')
    } finally {
      setSaving(false)
    }
  }

  if (loading) {
    return (
      <div className="profile-loading">
        <LoaderCircle size={22} className="profile-spinner" />
        <p>Loading your learning profile...</p>
      </div>
    )
  }

  return (
    <section className="profile-page">

      <div className="profile-heading">
        <div>
          <span className="profile-eyebrow">YOUR PERSONAL SPACE</span>
          <h1>Learner Profile</h1>
          <p>
            Tell your mentor about your skills, goals, and learning preferences.
          </p>
        </div>

        <div className="profile-heading-icon">
          <UserRound size={25} />
        </div>
      </div>

      <form className="profile-form" onSubmit={handleSubmit}>

        {/* Personal information */}
        <div className="profile-section">
          <div className="profile-section-heading">
            <h3>Personal information</h3>
            <p>Your basic learner details</p>
          </div>

          <div className="profile-field">
            <label htmlFor="full_name">Full name</label>
            <input
              id="full_name"
              name="full_name"
              value={profile.full_name}
              onChange={handleChange}
              placeholder="Enter your full name"
              required
            />
          </div>
        </div>

        {/* Career preferences */}
        <div className="profile-section">
          <div className="profile-section-heading">
            <h3>Career preferences</h3>
            <p>Help your mentor understand your career direction</p>
          </div>

          <div className="profile-field">
            <label htmlFor="target_role">Target developer role</label>
            <input
  id="target_role"
  name="target_role"
  value={profile.target_role}
  onChange={(e) => {
  handleChange(e)
  setProfile((prev) => ({
    ...prev,
    target_role_uri: '',
  }))
  searchCareers(e.target.value)
}}
  
  placeholder="Search any software or IT career..."
  autoComplete="off"
  required
/>

{careerLoading && <p>Searching careers...</p>}

{showCareerResults && careerResults.length > 0 && (
  <div className="career-search-results">
    {careerResults.map((career) => (
      <button
        type="button"
        key={career.uri}
       onClick={() => {
  setProfile((prev) => ({
    ...prev,
    target_role: career.title,
    target_role_uri: career.uri,
  }))
  setShowCareerResults(false)
  setCareerResults([])
}}
      >
        {career.title}
      </button>
    ))}
  </div>
)}
          </div>

          <div className="profile-field">
            <label htmlFor="experience_level">
              Current experience level
            </label>
            <select
              id="experience_level"
              name="experience_level"
              value={profile.experience_level}
              onChange={handleChange}
            >
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </select>
          </div>
        </div>

        {/* Technical skills */}
        <div className="profile-section">
          <div className="profile-section-heading">
            <h3>Technical skills</h3>
            <p>
              Add the technologies you know or are currently learning.
            </p>
          </div>

          <div className="profile-field">
            <label htmlFor="new-skill">Add a technical skill</label>

            <div className="profile-add-skill">
              <input
                id="new-skill"
                value={newSkill}
                onChange={(e) => setNewSkill(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === 'Enter') {
                    e.preventDefault()
                    handleAddSkill()
                  }
                }}
                placeholder="e.g. Python, Django, DevOps"
              />

              <button
                type="button"
                onClick={handleAddSkill}
                disabled={!newSkill.trim()}
              >
                <Plus size={17} />
                Add skill
              </button>
            </div>
          </div>

          {/* Removable skill tags */}
          <div className="profile-skill-tags">
            {skillList.length > 0 ? (
              skillList.map((skill) => (
                <div className="profile-skill-tag" key={skill}>
                  <span>{skill}</span>

                  <button
                    type="button"
                    onClick={() => handleRemoveSkill(skill)}
                    aria-label={`Remove ${skill}`}
                    title={`Remove ${skill}`}
                  >
                    <X size={15} />
                  </button>
                </div>
              ))
            ) : (
              <p className="profile-field-hint">
                No technical skills added yet.
              </p>
            )}
          </div>

          {/* Individual skill proficiency selectors */}
          {skillList.length > 0 && (
            <div className="profile-skill-levels">
              <div className="profile-section-heading">
                <h3>Skill proficiency</h3>
                <p>
                  Select your actual current level for each technology.
                </p>
              </div>

              <div className="profile-skill-grid">
                {skillList.map((skill) => (
                  <div className="profile-skill-row" key={skill}>
                    <label htmlFor={`skill-${skill}`}>
                      {skill}
                    </label>

                    <select
                      id={`skill-${skill}`}
                      value={profile.skill_proficiency?.[skill] || ''}
                      onChange={(e) =>
                        handleProficiencyChange(skill, e.target.value)
                      }
                    >
                      <option value="">Choose level</option>
                      <option value="comfortable">Comfortable</option>
                      <option value="learning">Currently learning</option>
                      <option value="not_started">Not started</option>
                    </select>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Learning preferences */}
        <div className="profile-section">
          <div className="profile-section-heading">
            <h3>Learning preferences</h3>
            <p>Customize your learning journey</p>
          </div>

          <div className="profile-field">
            <label htmlFor="daily_learning_hours">
              Daily learning availability (hours)
            </label>
            <input
              id="daily_learning_hours"
              name="daily_learning_hours"
              type="number"
              min="0.5"
              max="24"
              step="0.5"
              value={profile.daily_learning_hours}
              onChange={handleChange}
              required
            />
          </div>

          <div className="profile-field">
            <label htmlFor="learning_goal">Your learning goals</label>
            <textarea
              id="learning_goal"
              name="learning_goal"
              value={profile.learning_goal}
              onChange={handleChange}
              placeholder="What do you want to achieve in your software development journey?"
              rows={4}
            />
          </div>
        </div>

        {error && (
          <p className="profile-error">{error}</p>
        )}

        {success && (
          <p className="profile-success">{success}</p>
        )}

        <div className="profile-actions">
          <button type="submit" disabled={saving}>
            {saving ? (
              <>
                <LoaderCircle size={17} className="profile-spinner" />
                Saving...
              </>
            ) : (
              <>
                <Save size={17} />
                Save learning profile
              </>
            )}
          </button>
        </div>

      </form>
    </section>
  )
}

export default Profile
