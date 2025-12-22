import React, { useState, useRef, useEffect } from 'react';
import styles from './ChatWidget.module.css';

const ChatWidget = ({ onClose, isFloating = false }) => {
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

        const response = await fetch('/api/chat/ask_selected', {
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
        const response = await fetch('/api/chat/ask', {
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
    <div className={styles.tbChatRoot}>
      <div className={`${styles.tbChatContainer} ${isFloating ? styles.tbChatFloating : ''}`}>
        <div className={styles.tbChatHeader}>
          <div className={styles.tbChatHeaderContent}>
            <h3 className={styles.tbChatTitle}>Textbook Assistant</h3>
            <div className={styles.tbChatHeaderActions}>
              <button
                className={styles.tbChatMinimizeBtn}
                onClick={isFloating ? toggleMinimize : undefined}
                title={isMinimized ? "Expand" : "Minimize"}
              >
                {isMinimized ? '+' : '−'}
              </button>
              {isFloating && (
                <button
                  className={styles.tbChatCloseBtn}
                  onClick={onClose}
                  title="Close"
                >
                  ×
                </button>
              )}
            </div>
          </div>
          <p className={styles.tbChatIntro}>
            Ask questions about the robotics content
          </p>
          {selectedText && (
            <div className={styles.tbChatSelectedTextPreview}>
              <small>
                Selected: "{selectedText.substring(0, 50)}{selectedText.length > 50 ? '...' : ''}"
              </small>
              <button
                className={styles.tbChatClearSelectionBtn}
                onClick={() => setSelectedText('')}
                title="Clear selection"
              >
                Clear
              </button>
            </div>
          )}
        </div>

        <div className={styles.tbChatMessages}>
          {messages.length === 0 ? (
            <div className={styles.tbChatWelcome}>
              <p>Hello! I'm your AI assistant for the AI Robotics Textbook.</p>
              <p>Ask me questions about the content, and I'll provide answers based on the textbook material.</p>
              <p>You can also select text on the page and click the chat icon to ask questions about that specific content.</p>
            </div>
          ) : (
            messages.map((message) => (
              <div
                key={message.id}
                className={`${styles.tbChatMessage} ${styles[`tbChat${message.sender}Message`]}`}
              >
                <div className={styles.tbChatMessageText}>
                  {message.text.split('\n').map((line, i) => {
                    // Check if this line is a citation (starts with [number])
                    if (/^\[\d]+\]/.test(line.trim())) {
                      return (
                        <div key={i} className={styles.tbChatCitationLine}>
                          {line}
                        </div>
                      );
                    }
                    return <div key={i}>{line}</div>;
                  })}
                  {message.confidence !== undefined && message.confidence < 0.5 && (
                    <small className={styles.tbChatConfidenceNote}>
                      (Note: Response confidence is low)
                    </small>
                  )}
                </div>
              </div>
            ))
          )}
          {isLoading && (
            <div className={`${styles.tbChatMessage} ${styles.tbChatBotMessage}`}>
              <div className={styles.tbChatMessageText}>
                <div className={styles.tbChatTypingIndicator}>
                  <span className={styles.tbChatTypingDot}></span>
                  <span className={styles.tbChatTypingDot}></span>
                  <span className={styles.tbChatTypingDot}></span>
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <form className={styles.tbChatInputForm} onSubmit={handleSendMessage}>
          <input
            type="text"
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            placeholder={selectedText
              ? "Ask about selected text..."
              : "Ask a question about the textbook content..."}
            disabled={isLoading}
            className={styles.tbChatInput}
          />
          <button
            type="submit"
            disabled={isLoading || !inputValue.trim()}
            title={selectedText ? "Ask about selected text" : "Send message"}
            className={styles.tbChatSendBtn}
          >
            Send
          </button>
        </form>
      </div>
    </div>
  );
};

export default ChatWidget;