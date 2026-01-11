# Physical AI & Humanoid Robotics - Auth + Personalization

Welcome to the AI Robotics Textbook - a comprehensive learning platform for Physical AI and Humanoid Robotics with integrated user authentication and personalization features.

## About

This interactive textbook teaches the fundamentals of humanoid robotics, combining:
- Physical AI and Embodied Intelligence
- Four Core Technologies (ROS 2, Gazebo, NVIDIA Isaac, Vision-Language-Action)
- Interactive Learning with AI assistance
- Simulation and Testing environments
- RAG (Retrieval Augmented Generation) with proper citations
- **NEW: User Authentication and Personalization** - Personalized learning paths based on user background and goals

## Features

- **Interactive Learning**: Engage with our AI-powered chatbot assistant
- **Comprehensive Modules**: 50+ learning modules covering all aspects of robotics
- **Simulation Environment**: Practice with realistic simulation before real hardware
- **24/7 AI Support**: Get help anytime with our AI assistant
- **Academic Rigor**: Proper citations and verification for research
- **User Authentication**: Secure email/password registration and login
- **Personalization**: Content recommendations based on user background and learning goals
- **Profile Management**: Users can update their background information for better personalization

## Authentication & Personalization Features

- **User Registration**: Email/password registration with detailed background questionnaire (software/hardware experience, learning goals)
- **User Authentication**: Secure sign-in and sign-out functionality
- **Personalization**: Collection of user background to provide personalized content recommendations
- **Protected Content**: Access control for personalized sections based on authentication status
- **Profile Management**: Users can view and update their profile information

## Getting Started

1. Visit our website to start learning
2. Create an account to access personalized content
3. Complete the background questionnaire during signup to receive tailored recommendations
4. Browse through the textbook modules
5. Use the AI assistant for help
6. Practice with simulations

## Architecture

The implementation follows a microservice architecture:

### Auth API Service
- **Technology**: Node.js, TypeScript, Express
- **Authentication**: Better Auth with PostgreSQL adapter
- **Database**: Neon Postgres with Better Auth tables and custom user_profile table
- **Endpoints**:
  - `/api/auth/sign-up` - User registration
  - `/api/auth/sign-in` - User authentication
  - `/api/auth/sign-out` - Session termination
  - `/api/profile` - User profile management
  - `/api/recommendations` - Personalized content recommendations

### Docusaurus Frontend
- **Technology**: React, TypeScript, Docusaurus
- **Authentication Client**: Better Auth React client
- **Pages**:
  - `/signup` - Registration with background questionnaire
  - `/signin` - Login page
  - `/dashboard` - Personalized dashboard
  - `/profile` - User profile view and edit

## Technologies Used

- Docusaurus for documentation
- React for interactive components
- AI/ML for intelligent assistance
- Simulation frameworks for practical learning
- Better Auth for user authentication
- PostgreSQL for user data storage
- TypeScript for type safety

## Project Structure

```
auth-api/                    # Auth API service
├── src/
│   ├── server/             # Auth configuration and middleware
│   ├── services/           # Business logic services
│   └── types/              # Type definitions
├── migrations/             # Database migrations
├── tests/                  # Test files
├── package.json
├── tsconfig.json
└── .env
docusaurus/                 # Docusaurus frontend
├── src/
│   ├── components/         # React components
│   ├── pages/              # Docusaurus pages
│   ├── hooks/              # Custom hooks
│   └── utils/              # Utility functions
├── docusaurus.config.js    # Docusaurus configuration
└── package.json
specs/1-auth-personalization/ # Design documents
├── spec.md                 # Feature specification
├── plan.md                 # Implementation plan
├── tasks.md                # Task breakdown
├── data-model.md           # Data model
├── research.md             # Research findings
├── quickstart.md           # Quickstart guide
└── contracts/              # API contracts
```

## Contributing

We welcome contributions to improve the textbook content and functionality.

## License

This project is licensed under the MIT License.