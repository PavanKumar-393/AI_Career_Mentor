
import { useEffect, useState } from 'react'
import {
  Target,
  Code2,
  Database,
  Globe,
  LoaderCircle,
  ArrowRight,
} from 'lucide-react'

import {
  getCareerDomains,
  getCareerDomainSkills,
  getAssessmentQuestions,
  submitAssessment,
} from './api'

const skillIcons = {
  Python: Code2,
  Django: Database,
  Java: Code2,
  'Spring Boot': Code2,
  HTML: Globe,
  CSS: Globe,
  JavaScript: Code2,
  React: Code2,
  'Node.js': Code2,
  'REST APIs': Globe,
  SQL: Database,
  Kotlin: Code2,
  Flutter: Code2,
  Firebase: Database,
  Excel: Database,
  'Power BI': Database,
  Tableau: Database,
  Statistics: Database,
  Pandas: Database,
  NumPy: Database,
  'Machine Learning': Code2,
  'Scikit-learn': Code2,
  TensorFlow: Code2,
  PyTorch: Code2,
  NLP: Code2,
  LLMs: Code2,
  'Prompt Engineering': Code2,
  AWS: Database,
  Azure: Database,
  Linux: Code2,
  Git: Code2,
  Docker: Code2,
  Kubernetes: Database,
  Networking: Globe,
  'Manual Testing': Target,
  Selenium: Code2,
  'API Testing': Code2,
  PostgreSQL: Database,
  MySQL: Database,
  MongoDB: Database,
}

const difficultyLevels = [
  { value: 'beginner', label: 'Easy' },
  { value: 'intermediate', label: 'Medium' },
  { value: 'advanced', label: 'Hard' },
]

function SkillAssessment() {
  const [domains, setDomains] = useState([])
  const [skills, setSkills] = useState([])

  const [selectedDomain, setSelectedDomain] = useState(null)
  const [selectedSkill, setSelectedSkill] = useState('')
  const [selectedLevel, setSelectedLevel] = useState('beginner')

  const [loading, setLoading] = useState(true)
  const [skillsLoading, setSkillsLoading] = useState(false)
  const [error, setError] = useState('')

  // Quiz state
  const [questions, setQuestions] = useState([])
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0)
  const [answers, setAnswers] = useState({})
  const [quizStarted, setQuizStarted] = useState(false)
  const [submitting, setSubmitting] = useState(false)
  const [result, setResult] = useState(null)

  // Load all career domains
  useEffect(() => {
    let isMounted = true

    getCareerDomains()
      .then((data) => {
        if (isMounted) {
          setDomains(Array.isArray(data) ? data : [])
          setError('')
        }
      })
      .catch((err) => {
        if (isMounted) {
          setError(err.message || 'Unable to load career domains.')
        }
      })
      .finally(() => {
        if (isMounted) {
          setLoading(false)
        }
      })

    return () => {
      isMounted = false
    }
  }, [])

  // Load skills whenever the selected domain changes
  const handleDomainSelect = async (domain) => {
    setSelectedDomain(domain)
    setSelectedSkill('')
    setSkills([])
    setError('')

    setQuizStarted(false)
    setQuestions([])
    setAnswers({})
    setResult(null)

    setSkillsLoading(true)

    try {
      const data = await getCareerDomainSkills(domain.id)

      setSkills(data.skills || [])
    } catch (err) {
      setError(err.message || 'Unable to load skills.')
    } finally {
      setSkillsLoading(false)
    }
  }

  // Current question
  const currentQuestion = questions[currentQuestionIndex]

  const isCurrentQuestionAnswered =
    currentQuestion &&
    answers[currentQuestion.id] !== undefined

  // Select an answer
  const handleAnswerSelect = (questionId, optionIndex) => {
    setAnswers((previousAnswers) => ({
      ...previousAnswers,
      [questionId]: optionIndex,
    }))

    setError('')
  }

  // Navigate between questions
  const handleNextQuestion = () => {
    if (currentQuestionIndex < questions.length - 1) {
      setCurrentQuestionIndex((previous) => previous + 1)
    }
  }

  const handlePreviousQuestion = () => {
    if (currentQuestionIndex > 0) {
      setCurrentQuestionIndex((previous) => previous - 1)
    }
  }

  // Start assessment with 15 questions
  const startAssessment = async () => {
    if (!selectedDomain || !selectedSkill) {
      setError('Please select a career domain and skill.')
      return
    }

    setLoading(true)
    setError('')

    try {
      const data = await getAssessmentQuestions(
        selectedSkill,
        selectedLevel,
        15
      )

      if (!data.questions || data.questions.length !== 15) {
        throw new Error(
          'The assessment must contain exactly 15 questions. Please check the question bank.'
        )
      }

      setQuestions(data.questions)
      setCurrentQuestionIndex(0)
      setAnswers({})
      setResult(null)
      setQuizStarted(true)
    } catch (err) {
      setError(err.message || 'Unable to load assessment questions.')
    } finally {
      setLoading(false)
    }
  }

  // Submit assessment
  const handleSubmitAssessment = async () => {
    if (Object.keys(answers).length !== questions.length) {
      setError('Please answer all questions before submitting.')
      return
    }

    setSubmitting(true)
    setError('')

    try {
      const formattedAnswers = questions.map((question) => ({
        question_id: question.id,
        selected_option: answers[question.id],
      }))

      const data = await submitAssessment(
        selectedSkill,
        selectedLevel,
        formattedAnswers,
        selectedDomain.id
      )

      setResult(data)
    } catch (err) {
      setError(err.message || 'Unable to submit assessment.')
    } finally {
      setSubmitting(false)
    }
  }

  // Reset assessment
  const resetAssessment = () => {
    setSelectedDomain(null)
    setSelectedSkill('')
    setSelectedLevel('beginner')
    setSkills([])
    setQuestions([])
    setAnswers({})
    setCurrentQuestionIndex(0)
    setQuizStarted(false)
    setResult(null)
    setError('')
  }

  return (
    <section className="assessment-page">

      <div className="assessment-heading">
        <div>
          <div className="eyebrow">TEST YOUR KNOWLEDGE</div>
          <h1>Skill Assessment</h1>
          <p>
            Evaluate your technical skills and discover
            where you can improve.
          </p>
        </div>

        <div className="assessment-heading-icon">
          <Target size={25} />
        </div>
      </div>

      {/* Assessment Setup */}
      {!quizStarted && !result && (
        <div className="panel assessment-setup">

          <div className="panel-heading">
            <div>
              <h3>Start a new assessment</h3>
              <p>
                Choose your career domain, skill and difficulty level.
              </p>
            </div>
          </div>

          {loading ? (
            <div className="assessment-loading">
              <LoaderCircle size={20} />
              Loading career domains...
            </div>
          ) : (
            <>
              {error && (
                <p className="assessment-error">{error}</p>
              )}

              <h4>Select your career domain</h4>

              <div className="assessment-skill-grid">
                {domains.map((domain) => (
                  <button
                    key={domain.id}
                    className={`assessment-skill-card ${
                      selectedDomain?.id === domain.id
                        ? 'selected'
                        : ''
                    }`}
                    onClick={() => handleDomainSelect(domain)}
                  >
                    <Target size={21} />

                    <strong>{domain.name}</strong>

                    <span>
                      {domain.skill_count} skills available
                    </span>
                  </button>
                ))}
              </div>

              {selectedDomain && (
                <div className="assessment-level-section">
                  <h4>
                    Select a skill in {selectedDomain.name}
                  </h4>

                  {skillsLoading ? (
                    <div className="assessment-loading">
                      <LoaderCircle size={20} />
                      Loading skills...
                    </div>
                  ) : (
                    <div className="assessment-skill-grid">
                      {skills.map((skill) => {
                        const Icon = skillIcons[skill.name] || Code2

                        return (
                          <button
                            key={skill.id}
                            className={`assessment-skill-card ${
                              selectedSkill === skill.name
                                ? 'selected'
                                : ''
                            }`}
                            onClick={() => {
                              setSelectedSkill(skill.name)
                              setError('')
                            }}
                          >
                            <Icon size={21} />
                            <strong>{skill.name}</strong>
                            <span>15 questions per difficulty</span>
                          </button>
                        )
                      })}
                    </div>
                  )}
                </div>
              )}

              {selectedSkill && (
                <div className="assessment-level-section">
                  <h4>Choose difficulty</h4>

                  <div className="assessment-level-options">
                    {difficultyLevels.map((level) => (
                      <button
                        key={level.value}
                        className={`assessment-level-button ${
                          selectedLevel === level.value
                            ? 'selected'
                            : ''
                        }`}
                        onClick={() => setSelectedLevel(level.value)}
                      >
                        {level.label}
                      </button>
                    ))}
                  </div>
                </div>
              )}

              {error && (
                <p className="assessment-error">{error}</p>
              )}

              <button
                className="assessment-start-button"
                disabled={
                  !selectedDomain ||
                  !selectedSkill ||
                  skillsLoading
                }
                onClick={startAssessment}
              >
                Start assessment
                <ArrowRight size={17} />
              </button>
            </>
          )}
        </div>
      )}

      {/* Assessment Quiz */}
      {quizStarted && !result && currentQuestion && (
        <div className="panel assessment-quiz">

          <div className="assessment-quiz-header">
            <div>
              <span className="eyebrow">
                {selectedDomain?.name} · {selectedSkill} · {
                  difficultyLevels.find(
                    (level) => level.value === selectedLevel
                  )?.label
                }
              </span>

              <h2>Knowledge Check</h2>
            </div>

            <span className="assessment-question-count">
              Question {currentQuestionIndex + 1} of {questions.length}
            </span>
          </div>

          <div className="assessment-progress">
            <div
              className="assessment-progress-fill"
              style={{
                width: `${
                  ((currentQuestionIndex + 1) / questions.length) * 100
                }%`,
              }}
            />
          </div>

          <div className="assessment-question">
            <h3>
              {currentQuestionIndex + 1}. {currentQuestion.question}
            </h3>

            <div className="assessment-options">
              {currentQuestion.options.map((option, index) => (
                <button
                  key={index}
                  className={`assessment-option ${
                    answers[currentQuestion.id] === index
                      ? 'selected'
                      : ''
                  }`}
                  onClick={() =>
                    handleAnswerSelect(currentQuestion.id, index)
                  }
                >
                  <span className="assessment-option-letter">
                    {String.fromCharCode(65 + index)}
                  </span>

                  <span>{option}</span>
                </button>
              ))}
            </div>
          </div>

          {error && (
            <p className="assessment-error">{error}</p>
          )}

          <div className="assessment-quiz-actions">

            <button
              className="assessment-level-button"
              onClick={handlePreviousQuestion}
              disabled={currentQuestionIndex === 0}
            >
              Previous
            </button>

            {currentQuestionIndex < questions.length - 1 ? (
              <button
                className="assessment-start-button"
                onClick={handleNextQuestion}
                disabled={!isCurrentQuestionAnswered}
              >
                Next question
                <ArrowRight size={17} />
              </button>
            ) : (
              <button
                className="assessment-start-button"
                onClick={handleSubmitAssessment}
                disabled={!isCurrentQuestionAnswered || submitting}
              >
                {submitting ? 'Submitting...' : 'Submit assessment'}
              </button>
            )}

          </div>
        </div>
      )}

      {/* Assessment Results */}
      {result && (
        <div className="panel assessment-results">

          <div className="assessment-result-heading">
            <div className="eyebrow">ASSESSMENT COMPLETED</div>

            <h2>Your Assessment Results</h2>

            <p>
              {selectedDomain?.name} · {selectedSkill} · {
                difficultyLevels.find(
                  (level) => level.value === selectedLevel
                )?.label
              }
            </p>
          </div>

          <div className="assessment-score">
            <strong>{result.result.score}%</strong>
            <span>Overall score</span>
          </div>

          <div className="assessment-result-stats">
            <div>
              <strong>{result.result.correct_answers}</strong>
              <span>Correct answers</span>
            </div>

            <div>
              <strong>{result.result.total_questions}</strong>
              <span>Total questions</span>
            </div>
          </div>

          <div className="assessment-feedback">
            <h3>Answer Review</h3>

            {result.feedback.map((item, index) => {
              const question = questions.find(
                (q) => q.id === item.question_id
              )

              return (
                <div
                  className="assessment-feedback-item"
                  key={item.question_id}
                >
                  <div className="assessment-feedback-title">
                    <strong>
                      Question {index + 1}: {item.question}
                    </strong>

                    <span
                      className={
                        item.is_correct ? 'correct' : 'incorrect'
                      }
                    >
                      {item.is_correct ? 'Correct' : 'Incorrect'}
                    </span>
                  </div>

                  <p>
                    Your answer:{' '}
                    {question?.options[item.selected_option] ??
                      'Not available'}
                  </p>

                  <p>
                    Correct answer:{' '}
                    {question?.options[item.correct_option] ??
                      'Not available'}
                  </p>

                  <p className="assessment-explanation">
                    {item.explanation}
                  </p>
                </div>
              )
            })}
          </div>

          <button
            className="assessment-start-button"
            onClick={resetAssessment}
          >
            Start another assessment
            <ArrowRight size={17} />
          </button>

        </div>
      )}

    </section>
  )
}

export default SkillAssessment
