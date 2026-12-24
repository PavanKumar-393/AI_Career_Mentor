
import { useState } from 'react'
import {
  BookOpen,
  CheckCircle2,
  Circle,
  ChevronDown,
  ChevronUp,
} from 'lucide-react'

import {
  completeLesson,
  uncompleteLesson,
} from './api'

function Learning({ lessons, isLoading, onLessonCompleted }) {
  const [expandedModules, setExpandedModules] = useState({})
  const [savingLessons, setSavingLessons] = useState([])

  // Complete or uncomplete a lesson
  const handleComplete = async (lessonId) => {
    const lesson = lessons.find((item) => item.id === lessonId)

    if (!lesson || savingLessons.includes(lessonId)) return

    const wasCompleted = lesson.is_completed
    const newStatus = !wasCompleted
    const completedAt = newStatus
      ? new Date().toISOString()
      : null

    // Update the shared dashboard state immediately
    onLessonCompleted?.(
      lessonId,
      newStatus,
      completedAt
    )

    setSavingLessons((previous) => [...previous, lessonId])

    try {
      const response = newStatus
        ? await completeLesson(lessonId)
        : await uncompleteLesson(lessonId)

      // Synchronize with the actual backend response
      onLessonCompleted?.(
        lessonId,
        response.is_completed,
        response.completed_at
      )
    } catch (error) {
      console.error('Failed to update lesson:', error)

      // Revert the optimistic update if saving fails
      onLessonCompleted?.(
        lessonId,
        wasCompleted,
        lesson.completed_at
      )
    } finally {
      setSavingLessons((previous) =>
        previous.filter((id) => id !== lessonId)
      )
    }
  }

  // Group lessons by module
  const modules = Object.values(
    (lessons || []).reduce((groups, lesson) => {
      if (!groups[lesson.module]) {
        groups[lesson.module] = {
          id: lesson.module,
          name: lesson.module_name,
          lessons: [],
        }
      }

      groups[lesson.module].lessons.push(lesson)

      return groups
    }, {})
  )

  // Calculate progress
  const completedCount = lessons.filter(
    (lesson) => lesson.is_completed
  ).length

  const progress = lessons.length
    ? Math.round((completedCount / lessons.length) * 100)
    : 0

  // Expand or collapse modules
  const toggleModule = (moduleId) => {
    setExpandedModules((previous) => ({
      ...previous,
      [moduleId]: !previous[moduleId],
    }))
  }

 if (isLoading) {
  return <div className="learning-page">Loading your lessons...</div>
}

if (!lessons.length) {
  return (
    <div className="learning-page">
      <div className="learning-header">
        <div>
          <span className="section-eyebrow">YOUR LEARNING JOURNEY</span>
          <h2>My Learning</h2>
          <p>Build your skills one lesson at a time.</p>
        </div>
      </div>

      <div className="learning-overview">
        <div className="learning-overview-top">
          <div className="learning-overview-icon">
            <BookOpen size={20} />
          </div>
          <span>0 lessons available</span>
        </div>
      </div>

      <div className="learning-module">
        <div className="learning-module-header">
          <div className="learning-module-info">
            <BookOpen size={24} />
            <div>
              <h3>Your learning journey starts here</h3>
              <p>Choose your career goal in Settings to unlock your personalized lessons.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

  return (
    <div className="learning-page">

      <div className="learning-header">
        <div>
          <span className="section-eyebrow">
            YOUR LEARNING JOURNEY
          </span>
          <h2>My Learning</h2>
          <p>Build your skills one lesson at a time.</p>
        </div>
      </div>

      {/* Learning Progress */}
      <div className="learning-overview">
        <div className="learning-overview-top">
          <div className="learning-overview-icon">
            <BookOpen size={20} />
          </div>

          <span>
            {completedCount} of {lessons.length} lessons completed
          </span>
        </div>

        <div className="learning-progress-track">
          <div
            className="learning-progress-fill"
            style={{ width: `${progress}%` }}
          />
        </div>

        <strong>{progress}% complete</strong>
      </div>

      {/* Learning Modules */}
      <div className="learning-modules">
        {modules.map((module, index) => {
          const moduleCompleted = module.lessons.filter(
            (lesson) => lesson.is_completed
          ).length

          const isExpanded =
            expandedModules[module.id] ?? index === 0

          return (
            <article
              className="learning-module"
              key={module.id}
            >

              <button
                className="learning-module-header"
                onClick={() => toggleModule(module.id)}
              >
                <div className="learning-module-info">
                  <span className="learning-module-number">
                    {String(index + 1).padStart(2, '0')}
                  </span>

                  <div>
                    <h3>{module.name}</h3>
                    <p>
                      {moduleCompleted} of {module.lessons.length} lessons completed
                    </p>
                  </div>
                </div>

                {isExpanded
                  ? <ChevronUp size={20} />
                  : <ChevronDown size={20} />
                }
              </button>

              {isExpanded && (
                <div className="learning-lesson-list">
                  {module.lessons.map((lesson) => {
                    const isSaving = savingLessons.includes(lesson.id)

                    return (
                      <div
                        className="learning-lesson"
                        key={lesson.id}
                      >

                        <div className="learning-lesson-icon">
                          {lesson.is_completed
                            ? <CheckCircle2 size={20} />
                            : <Circle size={20} />
                          }
                        </div>

                        <div className="learning-lesson-content">
                          <h4>{lesson.title}</h4>
                          <p>{lesson.description}</p>
                        </div>

                        <button
                          className="learning-complete-button"
                          disabled={isSaving}
                          onClick={() => handleComplete(lesson.id)}
                        >
                          {isSaving
                            ? 'Saving...'
                            : lesson.is_completed
                              ? 'Mark incomplete'
                              : 'Mark complete'
                          }
                        </button>

                      </div>
                    )
                  })}
                </div>
              )}

            </article>
          )
        })}
      </div>
    </div>
  )
}

export default Learning
