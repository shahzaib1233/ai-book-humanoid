import React, { useState, useRef, useEffect } from 'react';
import { getApiUrl } from '../../config/api';
import './Chatbot.module.css';

const Chatbot = ({ onClose, isFloating = false }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [isMinimized, setIsMinimized] = useState(false);
  const messagesEndRef = useRef(null);
  const [selectedText, setSelectedText] = useState('');

  // Function to get selected text from the page
  const getSelectedText = () => {
    const selection = window.getSelection();
    return selection.toString().trim();
  };

  // Function to handle selected text questions
  const handleSelectedTextQuestion = () => {
    const selected = getSelectedText();
    if (selected) {
      setSelectedText(selected);
      setInputValue(`Question about selected text: `);
    }
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessageToBackend = async (message, isFromSelectedText = false) => {
    try {
      const requestBody = {
        question: message,
        user_id: 'docusaurus-user', // Could be replaced with actual user ID if available
        session_id: localStorage.getItem('chat_session_id') || null,
      };

      // If this is a selected text question, use the selected text mode
      if (isFromSelectedText && selectedText) {
        requestBody.selected_text = selectedText;

        const response = await fetch(getApiUrl('/api/chat/ask_selected'), {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(requestBody),
        });

        if (!response.ok) {
          throw new Error(`Backend error: ${response.status}`);
        }

        const data = await response.json();
        return data;
      } else {
        // Normal Q&A mode
        const response = await fetch(getApiUrl('/api/chat/ask'), {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(requestBody),
        });

        if (!response.ok) {
          throw new Error(`Backend error: ${response.status}`);
        }

        const data = await response.json();
        return data;
      }
    } catch (error) {
      console.error('Error communicating with backend:', error);
      // Return a user-friendly error message
      throw new Error('Backend server not available. Please make sure the Python backend is running on http://localhost:8000');
    }
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Check if this is a selected text question
    const isFromSelectedText = inputValue.startsWith('Question about selected text:');
    const question = isFromSelectedText ? inputValue.replace('Question about selected text: ', '').trim() : inputValue;

    // Add user message
    const userMessage = {
      id: Date.now(),
      text: inputValue,
      sender: 'user',
      timestamp: new Date().toISOString()
    };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Send message to backend
      const response = await sendMessageToBackend(question, isFromSelectedText);

      if (response.success && response.data) {
        // Store session ID for continuity
        if (response.data.session_id) {
          localStorage.setItem('chat_session_id', response.data.session_id);
        }

        // Create bot message - use the answer as is since backend already includes citations
        const botMessage = {
          id: Date.now() + 1,
          text: response.data.answer,
          sender: 'bot',
          confidence: response.data.confidence,
          citations: response.data.citations || [],
          timestamp: new Date().toISOString()
        };

        setMessages(prev => [...prev, botMessage]);
        setSelectedText(''); // Clear selected text after successful response
      } else {
        // Handle case where backend returns no success
        const errorMessage = {
          id: Date.now() + 1,
          text: response.message || 'Sorry, I could not process your request. Please try again.',
          sender: 'bot',
          timestamp: new Date().toISOString()
        };
        setMessages(prev => [...prev, errorMessage]);
      }
    } catch (error) {
      const errorMessage = {
        id: Date.now() + 1,
        text: 'Sorry, I encountered an error processing your request. Please make sure the backend server is running.',
        sender: 'bot',
        timestamp: new Date().toISOString()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const toggleMinimize = () => {
    setIsMinimized(!isMinimized);
  };

  if (isMinimized && !isFloating) {
    return (
      <div className="chatbot-minimized" onClick={toggleMinimize}>
        <div className="chatbot-minimized-header">
          <span>Textbook Assistant</span>
          {messages.length > 0 && <span className="unread-count">{messages.length}</span>}
        </div>
      </div>
    );
  }

  return (
    <div
      className={`tb-chat-root tb-chat-container ${isFloating ? 'tb-chat-floating' : ''}`}
      style={{
        all: 'unset',
        position: isFloating ? 'fixed' : 'relative',
        bottom: isFloating ? '90px' : 'auto',
        right: isFloating ? '24px' : 'auto',
        width: isFloating ? '400px' : 'auto',
        height: isFloating ? '520px' : 'auto',
        maxWidth: isFloating ? '92vw' : '100%',
        maxHeight: isFloating ? '80vh' : 'none',
        zIndex: 10000,
        fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        boxSizing: 'border-box',
        display: 'flex',
        flexDirection: 'column',
        boxShadow: '0 10px 40px rgba(0, 0, 0, 0.15)',
        borderRadius: '16px',
        background: 'white',
        overflow: 'hidden',
        animation: isFloating ? 'tb-chat-slideIn 0.3s ease-out' : 'none'
      }}
    >
      <div
        style={{
          all: 'unset',
          background: 'linear-gradient(135deg, #2e8555, #2a7f4f)',
          color: 'white',
          padding: '20px',
          textAlign: 'left',
          borderBottom: '1px solid rgba(255, 255, 255, 0.1)',
          flex: '0 0 auto',
          boxSizing: 'border-box'
        }}
        className="tb-chat-header"
      >
        <div
          style={{
            all: 'unset',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            marginBottom: '8px'
          }}
          className="tb-chat-header-content"
        >
          <h3
            style={{
              all: 'unset',
              margin: '0',
              fontSize: '1.3rem',
              fontWeight: '600',
              color: 'white'
            }}
          >
            Textbook Assistant
          </h3>
          <div
            style={{
              all: 'unset',
              display: 'flex',
              gap: '8px'
            }}
            className="tb-chat-header-actions"
          >
            <button
              className="tb-chat-minimize-btn"
              onClick={isFloating ? toggleMinimize : undefined}
              title={isMinimized ? "Expand" : "Minimize"}
              style={{
                all: 'unset',
                background: 'rgba(255, 255, 255, 0.2)',
                border: 'none',
                color: 'white',
                cursor: 'pointer',
                fontSize: '1.2rem',
                padding: '6px',
                borderRadius: '8px',
                width: '32px',
                height: '32px',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                transition: 'all 0.2s ease',
                display: isFloating ? 'flex' : 'none'
              }}
            >
              {isMinimized ? '+' : '−'}
            </button>
            {isFloating && (
              <button
                className="tb-chat-close-btn"
                onClick={onClose}
                title="Close"
                style={{
                  all: 'unset',
                  background: 'rgba(255, 255, 255, 0.2)',
                  border: 'none',
                  color: 'white',
                  cursor: 'pointer',
                  fontSize: '1.2rem',
                  padding: '6px',
                  borderRadius: '8px',
                  width: '32px',
                  height: '32px',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  transition: 'all 0.2s ease'
                }}
              >
                ×
              </button>
            )}
          </div>
        </div>
        <p
          style={{
            all: 'unset',
            margin: '4px 0 0 0',
            fontSize: '0.9rem',
            opacity: '0.9',
            color: 'rgba(255, 255, 255, 0.9)'
          }}
          className="tb-chat-intro"
        >
          Ask questions about the robotics content
        </p>
        {selectedText && (
          <div
            style={{
              all: 'unset',
              background: 'rgba(255, 255, 255, 0.2)',
              padding: '8px 12px',
              borderRadius: '8px',
              marginTop: '12px',
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              fontSize: '0.85rem',
              boxSizing: 'border-box'
            }}
            className="tb-chat-selected-text-preview"
          >
            <small style={{ all: 'unset' }}>
              Selected: "{selectedText.substring(0, 50)}{selectedText.length > 50 ? '...' : ''}"
            </small>
            <button
              className="tb-chat-clear-selection-btn"
              onClick={() => setSelectedText('')}
              title="Clear selection"
              style={{
                all: 'unset',
                background: 'rgba(255, 255, 255, 0.3)',
                border: 'none',
                color: 'white',
                cursor: 'pointer',
                padding: '4px 10px',
                borderRadius: '6px',
                fontSize: '0.8rem',
                transition: 'all 0.2s ease'
              }}
            >
              Clear
            </button>
          </div>
        )}
      </div>

      <div
        style={{
          all: 'unset',
          flex: 1,
          overflowY: 'auto',
          padding: '20px',
          display: 'flex',
          flexDirection: 'column',
          gap: '16px',
          background: 'linear-gradient(135deg, #fafbfc 0%, #ffffff 100%)',
          boxSizing: 'border-box'
        }}
        className="tb-chat-messages"
      >
        {messages.length === 0 ? (
          <div
            style={{
              all: 'unset',
              textAlign: 'center',
              color: '#666',
              fontStyle: 'italic',
              padding: '30px 20px',
              fontSize: '0.95rem',
              lineHeight: '1.6'
            }}
            className="tb-chat-welcome"
          >
            <p style={{ all: 'unset' }}>Hello! I'm your AI assistant for the AI Robotics Textbook.</p>
            <p style={{ all: 'unset' }}>Ask me questions about the content, and I'll provide answers based on the textbook material.</p>
            <p style={{ all: 'unset' }}>You can also select text on the page and click the chat icon to ask questions about that specific content.</p>
          </div>
        ) : (
          messages.map((message) => (
            <div
              key={message.id}
              style={{
                all: 'unset',
                maxWidth: '85%',
                padding: '14px 18px',
                borderRadius: '18px',
                lineHeight: '1.5',
                boxShadow: '0 2px 6px rgba(0, 0, 0, 0.05)',
                animation: 'tb-chat-fadeIn 0.3s ease-out',
                position: 'relative',
                alignSelf: message.sender === 'user' ? 'flex-end' : 'flex-start',
                background: message.sender === 'user'
                  ? 'linear-gradient(135deg, #2e8555, #2a7f4f)'
                  : 'white',
                color: message.sender === 'user' ? 'white' : '#333',
                border: message.sender === 'bot' ? '1px solid #e9ecef' : 'none',
                borderBottomLeftRadius: message.sender === 'bot' ? '4px' : '18px',
                borderBottomRightRadius: message.sender === 'user' ? '4px' : '18px',
                borderTopLeftRadius: message.sender === 'bot' ? '18px' : '4px',
                borderTopRightRadius: message.sender === 'user' ? '18px' : '4px',
                boxShadow: message.sender === 'bot' ? '0 4px 12px rgba(0, 0, 0, 0.06)' : '0 2px 6px rgba(0, 0, 0, 0.05)'
              }}
              className={`tb-chat-message tb-chat-${message.sender}-message`}
            >
              <div
                style={{
                  all: 'unset'
                }}
                className="tb-chat-message-text"
              >
                {message.text.split('\n').map((line, i) => {
                  // Check if this line is a citation (starts with [number])
                  if (/^\[\d]+\]/.test(line.trim())) {
                    return (
                      <div
                        key={i}
                        style={{
                          all: 'unset',
                          color: '#6c757d',
                          fontSize: '0.85rem',
                          fontStyle: 'italic',
                          marginTop: '4px',
                          padding: '2px 0'
                        }}
                        className="tb-chat-citation-line"
                      >
                        {line}
                      </div>
                    );
                  }
                  return <div key={i} style={{ all: 'unset' }}>{line}</div>;
                })}
                {message.confidence !== undefined && message.confidence < 0.5 && (
                  <small
                    style={{
                      all: 'unset',
                      color: '#ffcc00',
                      fontStyle: 'italic',
                      fontSize: '0.8rem',
                      display: 'block',
                      marginTop: '4px'
                    }}
                    className="tb-chat-confidence-note"
                  >
                    (Note: Response confidence is low)
                  </small>
                )}
              </div>
            </div>
          ))
        )}
        {isLoading && (
          <div
            style={{
              all: 'unset',
              maxWidth: '85%',
              padding: '14px 18px',
              borderRadius: '18px',
              lineHeight: '1.5',
              boxShadow: '0 2px 6px rgba(0, 0, 0, 0.05)',
              position: 'relative',
              alignSelf: 'flex-start',
              background: 'white',
              color: '#333',
              border: '1px solid #e9ecef',
              borderBottomLeftRadius: '4px',
              borderTopLeftRadius: '18px',
              borderTopRightRadius: '18px',
              boxShadow: '0 4px 12px rgba(0, 0, 0, 0.06)',
              animation: 'tb-chat-fadeIn 0.3s ease-out'
            }}
            className="tb-chat-message tb-chat-bot-message"
          >
            <div
              style={{
                all: 'unset'
              }}
              className="tb-chat-message-text"
            >
              <div
                style={{
                  all: 'unset',
                  display: 'flex',
                  gap: '4px',
                  alignItems: 'center'
                }}
                className="tb-chat-typing-indicator"
              >
                <span style={{ all: 'unset', width: '8px', height: '8px', backgroundColor: '#666', borderRadius: '50%', display: 'inline-block', animation: 'tb-chat-typing 1.4s infinite ease-in-out', animationDelay: '0s' }}></span>
                <span style={{ all: 'unset', width: '8px', height: '8px', backgroundColor: '#666', borderRadius: '50%', display: 'inline-block', animation: 'tb-chat-typing 1.4s infinite ease-in-out', animationDelay: '-0.32s' }}></span>
                <span style={{ all: 'unset', width: '8px', height: '8px', backgroundColor: '#666', borderRadius: '50%', display: 'inline-block', animation: 'tb-chat-typing 1.4s infinite ease-in-out', animationDelay: '-0.16s' }}></span>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form
        style={{
          all: 'unset',
          display: 'flex',
          padding: '20px',
          background: 'white',
          borderTop: '1px solid #e9ecef',
          boxShadow: '0 -2px 10px rgba(0, 0, 0, 0.03)',
          flex: '0 0 auto',
          boxSizing: 'border-box'
        }}
        className="tb-chat-input-form"
        onSubmit={handleSendMessage}
      >
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder={selectedText
            ? "Ask about selected text..."
            : "Ask a question about the textbook content..."}
          disabled={isLoading}
          style={{
            all: 'unset',
            flex: 1,
            padding: '14px 20px',
            border: '1px solid #e1e5e9',
            borderRadius: '24px',
            fontSize: '1rem',
            marginRight: '10px',
            background: '#f8f9fa',
            transition: 'all 0.2s ease',
            color: '#333',
            boxSizing: 'border-box'
          }}
          className="tb-chat-input"
        />
        <button
          type="submit"
          disabled={isLoading || !inputValue.trim()}
          title={selectedText ? "Ask about selected text" : "Send message"}
          style={{
            all: 'unset',
            padding: '14px 22px',
            background: 'linear-gradient(135deg, #2e8555, #2a7f4f)',
            color: 'white',
            border: 'none',
            borderRadius: '24px',
            cursor: isLoading || !inputValue.trim() ? 'not-allowed' : 'pointer',
            fontSize: '1rem',
            fontWeight: '500',
            transition: 'all 0.2s ease',
            boxShadow: '0 2px 8px rgba(46, 133, 85, 0.2)',
            transform: isLoading || !inputValue.trim() ? 'none' : 'translateY(0)',
            pointerEvents: isLoading || !inputValue.trim() ? 'none' : 'auto'
          }}
          className="tb-chat-send-btn"
        >
          Send
        </button>
      </form>
    </div>
  );
};

export default Chatbot;