// API Configuration
const API_CONFIG = {
  // Base URL for the backend - can be changed based on environment
  BASE_URL: typeof window !== 'undefined'
    ? (window.REACT_APP_API_BASE_URL || 'http://localhost:8000')
    : (typeof process !== 'undefined' && process.env
      ? (process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000')
      : 'http://localhost:8000'),

  // API endpoints
  ENDPOINTS: {
    CHAT_ASK: '/api/chat/ask',
    CHAT_ASK_SELECTED: '/api/chat/ask_selected',
    INGEST_RUN: '/api/ingest/run',
    HEALTH: '/api/health'
  },

  // Default request configuration
  DEFAULT_HEADERS: {
    'Content-Type': 'application/json',
  },

  // Timeout settings (in milliseconds)
  TIMEOUT: 30000, // 30 seconds
};

// Helper function to construct API URLs
const getApiUrl = (endpoint) => {
  return API_CONFIG.BASE_URL + endpoint;
};

export { API_CONFIG, getApiUrl };