import cors from 'cors';
import { auth } from './auth';

// Configure CORS for Docusaurus domain access
export const corsOptions = {
  origin: process.env.NODE_ENV === 'production'
    ? process.env.DOCUSERAUS_URL || 'https://your-docusaurus-site.com'
    : 'http://localhost:3000', // Default Docusaurus development port
  credentials: true,
  optionsSuccessStatus: 200,
  methods: ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
  allowedHeaders: ['Content-Type', 'Authorization', 'Accept'],
};

export const corsMiddleware = cors(corsOptions);

// Session validation middleware for protected content
export const validateSession = auth.middleware;

// Alternative middleware function for more granular control
export const requireAuth = (req: any, res: any, next: any) => {
  if (!req.session || !req.session.user) {
    return res.status(401).json({
      error: {
        code: 'UNAUTHORIZED',
        message: 'Authentication required'
      }
    });
  }
  next();
};