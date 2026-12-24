
const API_BASE_URL =
  import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api'

const ACCESS_KEY = 'career-mentor-access'
const REFRESH_KEY = 'career-mentor-refresh'

let refreshPromise = null

// Prevent duplicate simultaneous GET requests
const pendingGetRequests = new Map()


// Common API request
async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
  })

  const data = await response.json().catch(() => ({}))

  if (!response.ok) {
    const message =
      data.detail ||
      Object.values(data).flat().join(' ') ||
      'Something went wrong. Please try again.'

    throw new Error(message)
  }

  return data
}


// Register user
export function registerUser(userData) {
  return apiRequest('/accounts/register/', {
    method: 'POST',
    body: JSON.stringify(userData),
  })
}


// Login user
export function loginUser(credentials) {
  return apiRequest('/accounts/login/', {
    method: 'POST',
    body: JSON.stringify(credentials),
  })
}


// Refresh access token
export async function refreshAccessToken() {
  if (refreshPromise) {
    return refreshPromise
  }

  refreshPromise = (async () => {
    const refresh = localStorage.getItem(REFRESH_KEY)

    if (!refresh) {
      throw new Error('Your session has expired. Please sign in again.')
    }

    try {
      const result = await apiRequest('/accounts/token/refresh/', {
        method: 'POST',
        body: JSON.stringify({ refresh }),
      })

      if (!result.access) {
        throw new Error('Could not refresh your session.')
      }

      localStorage.setItem(ACCESS_KEY, result.access)

      return result.access
    } catch (error) {
      localStorage.removeItem(ACCESS_KEY)
      localStorage.removeItem(REFRESH_KEY)

      window.dispatchEvent(new Event('auth-expired'))

      throw error
    } finally {
      refreshPromise = null
    }
  })()

  return refreshPromise
}


// Authenticated API request

export async function authenticatedRequest(endpoint, options = {}) {
  const method = (options.method || 'GET').toUpperCase()
  const access = localStorage.getItem(ACCESS_KEY)

  if (!access) {
    throw new Error('Please sign in to continue.')
  }

  // Include the access token so different accounts never share GET requests.
  const requestKey = `${access}:${endpoint}`

  if (method === 'GET' && pendingGetRequests.has(requestKey)) {
    return pendingGetRequests.get(requestKey)
  }

  const requestPromise = (async () => {
    const sendRequest = (token) =>
      fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        headers: {
          'Content-Type': 'application/json',
          ...options.headers,
          Authorization: `Bearer ${token}`,
        },
      })

    let response = await sendRequest(access)

    if (response.status === 401) {
      const newAccess = await refreshAccessToken()
      response = await sendRequest(newAccess)
    }

    const data = await response.json().catch(() => ({}))

    if (!response.ok) {
      throw new Error(
        data.detail ||
        Object.values(data).flat().join(' ') ||
        'Request failed.'
      )
    }

    return data
  })()

  if (method === 'GET') {
    pendingGetRequests.set(requestKey, requestPromise)

    try {
      return await requestPromise
    } finally {
      if (pendingGetRequests.get(requestKey) === requestPromise) {
        pendingGetRequests.delete(requestKey)
      }
    }
  }

  return requestPromise
}



// Logout user
export function logoutUser(access, refresh) {
  return apiRequest('/accounts/logout/', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${access}`,
    },
    body: JSON.stringify({ refresh }),
  })
}


// Get current authenticated user
export function getCurrentUser() {
  return authenticatedRequest('/accounts/me/')
}


// AI Mentor conversations

export function getConversations() {
  return authenticatedRequest('/mentor/conversations/')
}

export function createConversation(title = 'New Conversation') {
  return authenticatedRequest('/mentor/conversations/', {
    method: 'POST',
    body: JSON.stringify({ title }),
  })
}

export function getConversation(conversationId) {
  return authenticatedRequest(`/mentor/conversations/${conversationId}/`)
}

export function deleteConversation(conversationId) {
  return authenticatedRequest(`/mentor/conversations/${conversationId}/`, {
    method: 'DELETE',
  })
}

export function sendChatMessage(conversationId, content) {
  return authenticatedRequest(
    `/mentor/conversations/${conversationId}/messages/`,
    {
      method: 'POST',
      body: JSON.stringify({ content }),
    }
  )
}


// Learner profile

export function getUserProfile() {
  return authenticatedRequest('/accounts/profile/')
}

export function updateUserProfile(profileData) {
  return authenticatedRequest('/accounts/profile/', {
    method: 'PATCH',
    body: JSON.stringify(profileData),
  })
}


// Learning activities

export function getLearningActivities() {
  return authenticatedRequest('/learning/activities/')
}

export function createLearningActivity(activityData) {
  return authenticatedRequest('/learning/activities/', {
    method: 'POST',
    body: JSON.stringify(activityData),
  })
}


// Lessons

export function getLessons() {
  return authenticatedRequest('/learning/lessons/')
}

export function completeLesson(lessonId) {
  return authenticatedRequest(`/learning/lessons/${lessonId}/complete/`, {
    method: 'POST',
  })
}

export function uncompleteLesson(lessonId) {
  return authenticatedRequest(`/learning/lessons/${lessonId}/complete/`, {
    method: 'DELETE',
  })
}



// Skill Assessment

 // Skill Assessment

// Get all available career domains
export function getCareerDomains() {
  return authenticatedRequest('/careers/domains/')
}

// Get skills belonging to a selected career domain
export function getCareerDomainSkills(domainId) {
  return authenticatedRequest(`/careers/domains/${domainId}/skills/`)
}

// Get assessment questions
export function getAssessmentQuestions(skill, level, count = 15) {
  return authenticatedRequest('/careers/questions/', {
    method: 'POST',
    body: JSON.stringify({
      skill,
      level,
      count,
    }),
  })
}

// Submit assessment with selected career domain
export function submitAssessment(skill, level, answers, domainId) {
  return authenticatedRequest('/careers/submit/', {
    method: 'POST',
    body: JSON.stringify({
      skill,
      level,
      answers,
      domain_id: domainId,
    }),
  })
}

// Get assessment history
export function getAssessmentHistory() {
  return authenticatedRequest('/careers/history/')
}
