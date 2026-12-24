
import { useEffect, useRef, useState } from 'react'
import {
  getConversations,
  createConversation,
  getConversation,
  deleteConversation,
  sendChatMessage,
} from './api'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { Copy, Check } from 'lucide-react'

function Mentor() {
  const messagesEndRef = useRef(null)

  const [conversations, setConversations] = useState([])
  const [activeConversation, setActiveConversation] = useState(null)
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(true)
  const [loadingHistory, setLoadingHistory] = useState(false)
  const [sending, setSending] = useState(false)
  const [error, setError] = useState('')
  const [copiedMessageId, setCopiedMessageId] = useState(null)

  // Automatically scroll to the latest message
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: 'smooth',
      block: 'end',
    })
  }, [messages, sending, loadingHistory])

  // Load conversation history
  useEffect(() => {
    let isMounted = true

    getConversations()
      .then((data) => {
        if (isMounted) {
          setConversations(data)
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

  // Start a new chat
  const handleNewChat = () => {
    setActiveConversation(null)
    setMessages([])
    setInput('')
    setError('')
  }

  // Open an existing conversation
  const handleOpenConversation = async (id) => {
    setLoadingHistory(true)
    setError('')

    try {
      const data = await getConversation(id)
      setActiveConversation(data)
      setMessages(data.messages || [])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoadingHistory(false)
    }
  }

  // Send a message
  const handleSendMessage = async (e) => {
    e.preventDefault()

    const content = input.trim()

    if (!content || sending) return

    setError('')
    setSending(true)
    setInput('')

    try {
      let conversation = activeConversation

      if (!conversation) {
        conversation = await createConversation(
          content.slice(0, 50)
        )

        setActiveConversation(conversation)
        setConversations((prev) => [
          conversation,
          ...prev,
        ])
      }

      const response = await sendChatMessage(
        conversation.id,
        content
      )

      setMessages((prev) => [
        ...prev,
        response.user_message,
        response.assistant_message,
      ])

      setConversations((prev) => [
        {
          ...conversation,
          updated_at: new Date().toISOString(),
        },
        ...prev.filter((item) => item.id !== conversation.id),
      ])
    } catch (err) {
      setInput(content)
      setError(err.message || 'Unable to send your message.')
    } finally {
      setSending(false)
    }
  }

  // Delete a conversation
  const handleDeleteConversation = async (id) => {
    const confirmed = window.confirm(
      'Are you sure you want to delete this conversation?'
    )

    if (!confirmed) return

    try {
      await deleteConversation(id)

      setConversations((prev) =>
        prev.filter((item) => item.id !== id)
      )

      if (activeConversation?.id === id) {
        handleNewChat()
      }
    } catch (err) {
      setError(err.message)
    }
  }

  // Copy AI response
  const handleCopyMessage = async (message) => {
    try {
      await navigator.clipboard.writeText(message.content)
      setCopiedMessageId(message.id)

      setTimeout(() => {
        setCopiedMessageId(null)
      }, 2000)
    } catch (error) {
      console.error('Failed to copy response:', error)
    }
  }

  return (
    <section className="mentor-layout">

      <aside className="mentor-sidebar">

        <div className="mentor-sidebar-header">
          <h2>AI Mentor</h2>
          <p>Your learning companion</p>
        </div>

        <button
          className="mentor-new-chat"
          onClick={handleNewChat}
        >
          + New Chat
        </button>

        <div className="mentor-history">
          <p className="mentor-history-label">
            YOUR CONVERSATIONS
          </p>

          {loading && <p>Loading chats...</p>}

          {!loading && conversations.length === 0 && (
            <p className="mentor-empty-history">
              No conversations yet.
            </p>
          )}

          {conversations.map((conversation) => (
            <div
              key={conversation.id}
              className={`mentor-history-item ${
                activeConversation?.id === conversation.id
                  ? 'active'
                  : ''
              }`}
            >
              <button
                className="mentor-history-open"
                onClick={() =>
                  handleOpenConversation(conversation.id)
                }
              >
                {conversation.title}
              </button>

              <button
                className="mentor-delete-chat"
                onClick={() =>
                  handleDeleteConversation(conversation.id)
                }
                title="Delete conversation"
                aria-label="Delete conversation"
              >
                ×
              </button>
            </div>
          ))}
        </div>

      </aside>

      <main className="mentor-chat-area">

        <header className="mentor-chat-header">
          <div>
            <h2>
              {activeConversation?.title || 'Your AI Mentor'}
            </h2>
            <p>Personalized software development guidance</p>
          </div>
        </header>

        <div className="mentor-messages">

          {loadingHistory && (
            <p className="mentor-status">
              Loading conversation...
            </p>
          )}

          {!loadingHistory && messages.length === 0 && (
            <div className="mentor-welcome">
              <h1>Let's build your future.</h1>
              <p>
                Ask me about Python, Django, React,
                projects, learning plans, or software
                development careers.
              </p>
            </div>
          )}

          {messages.map((message) => (
            <div
              key={message.id}
              className={`mentor-message ${
                message.role === 'user'
                  ? 'user-message'
                  : 'assistant-message'
              }`}
            >
              <div className="mentor-message-role">
                {message.role === 'user' ? 'You' : 'AI Mentor'}
              </div>

              {message.role === 'assistant' && (
                <div className="mentor-message-top">
                  <button
                    className="mentor-copy-button"
                    onClick={() => handleCopyMessage(message)}
                    title="Copy response"
                    aria-label="Copy AI response"
                  >
                    {copiedMessageId === message.id ? (
                      <>
                        <Check size={14} />
                        <span>Copied</span>
                      </>
                    ) : (
                      <>
                        <Copy size={14} />
                        <span>Copy</span>
                      </>
                    )}
                  </button>
                </div>
              )}

              <div className="mentor-message-content">
                {message.role === 'assistant' ? (
                  <ReactMarkdown remarkPlugins={[remarkGfm]}>
                    {message.content}
                  </ReactMarkdown>
                ) : (
                  message.content
                )}
              </div>
            </div>
          ))}

          {sending && (
            <div className="mentor-message assistant-message">
              <div className="mentor-message-role">
                AI Mentor
              </div>

              <div className="mentor-typing">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          )}

          {/* Auto-scroll target */}
          <div ref={messagesEndRef} />

        </div>

        {error && (
          <p className="mentor-error">{error}</p>
        )}

        <form
          className="mentor-composer"
          onSubmit={handleSendMessage}
        >
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault()
                e.currentTarget.form?.requestSubmit()
              }
            }}
            placeholder="Ask your AI mentor anything..."
            rows={1}
            disabled={sending}
          />

          <button
            type="submit"
            disabled={!input.trim() || sending}
          >
            {sending ? 'Sending...' : 'Send'}
          </button>
        </form>

        <p className="mentor-disclaimer">
          AI Mentor can make mistakes. Verify important information.
        </p>

      </main>

    </section>
  )
}

export default Mentor
