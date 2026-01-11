# Quickstart: Auth + Personalization Setup

## Overview
This guide provides step-by-step instructions for setting up the authentication and personalization system with Better Auth, Neon Postgres, and Docusaurus integration.

## Prerequisites
- Node.js 18+ installed
- PostgreSQL client (pg) installed
- Neon Postgres database with credentials
- Docusaurus project already set up
- Better Auth package installed

## Phase 1: Auth API Service Setup

### 1. Initialize Auth API Project
```bash
mkdir auth-api
cd auth-api
npm init -y
npm install better-auth @better-auth/node pg dotenv
npm install -D typescript @types/node
```

### 2. Configure Environment Variables
Create `.env` file in auth-api directory:
```env
DATABASE_URL="your_neon_postgres_connection_string"
AUTH_SECRET="your_auth_secret_key"
AUTH_API_URL="http://localhost:3001"  # or your deployed URL
```

### 3. Set up Better Auth Configuration
Create `src/server/auth.ts`:
```typescript
import { betterAuth } from "better-auth";
import { postgresAdapter } from "@better-auth/postgres-adapter";
import { Pool } from "pg";

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export const auth = betterAuth({
  database: postgresAdapter(pool, {
    provider: "pg",
  }),
  socialProviders: {
    // Add social providers if needed
  },
  emailAndPassword: {
    enabled: true,
    requireEmailVerification: false, // Set to true if email verification needed
  },
  advanced: {
    trustHost: true,
  },
  account: {
    accountModel: {
      create: {
        additionalFields: {
          // Define custom fields if needed
        }
      }
    }
  }
});
```

### 4. Create Custom Profile Routes
Create `src/server/routes.ts`:
```typescript
import { auth } from "./auth";
import { pool } from "../services/database"; // You'll create this

export const profileRoutes = {
  getProfile: auth.api.createAPI(async (ctx) => {
    const userId = ctx.session.user.id;
    const result = await pool.query(
      "SELECT * FROM user_profile WHERE user_id = $1",
      [userId]
    );
    return result.rows[0] || null;
  }),

  updateProfile: auth.api.createAPI(async (ctx) => {
    const userId = ctx.session.user.id;
    const { software_level, software_interests, hardware_level, hardware_exposure, learning_goal } = ctx.body;

    // Validate input
    // ... validation logic

    const result = await pool.query(`
      INSERT INTO user_profile (user_id, software_level, software_interests, hardware_level, hardware_exposure, learning_goal)
      VALUES ($1, $2, $3, $4, $5, $6)
      ON CONFLICT (user_id)
      DO UPDATE SET
        software_level = EXCLUDED.software_level,
        software_interests = EXCLUDED.software_interests,
        hardware_level = EXCLUDED.hardware_level,
        hardware_exposure = EXCLUDED.hardware_exposure,
        learning_goal = EXCLUDED.learning_goal,
        updated_at = CURRENT_TIMESTAMP
      RETURNING *
    `, [userId, software_level, software_interests, hardware_level, hardware_exposure, learning_goal]);

    return result.rows[0];
  })
};
```

### 5. Set up Database Service
Create `src/services/database.ts`:
```typescript
import { Pool } from "pg";

export const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  max: 20, // Maximum number of clients in the pool
  idleTimeoutMillis: 30000, // Close idle clients after 30 seconds
  connectionTimeoutMillis: 2000, // Return an error after 2 seconds if connection could not be established
});
```

### 6. Create Server Entry Point
Create `src/index.ts`:
```typescript
import express from "express";
import { auth } from "./server/auth";
import { profileRoutes } from "./server/routes";

const app = express();
app.use(express.json());

// Mount Better Auth routes
app.use(auth.endpoint);

// Mount custom profile routes
app.get("/api/profile", profileRoutes.getProfile);
app.post("/api/profile", profileRoutes.updateProfile);

const PORT = process.env.PORT || 3001;
app.listen(PORT, () => {
  console.log(`Auth API server running on port ${PORT}`);
});
```

### 7. Create Database Migration
Create `migrations/001-create-user-profile.sql`:
```sql
CREATE TABLE user_profile (
    user_id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    software_level VARCHAR(20) CHECK (software_level IN ('Beginner', 'Intermediate', 'Advanced')),
    software_interests JSONB,
    hardware_level VARCHAR(20) CHECK (hardware_level IN ('None', 'Basic', 'Intermediate', 'Advanced')),
    hardware_exposure JSONB,
    learning_goal VARCHAR(20) CHECK (learning_goal IN ('ROS2', 'Sim', 'Isaac', 'ROS2', 'Sim', 'Isaac', 'VLA', 'Capstone')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX idx_user_profile_software_level ON user_profile(software_level);
CREATE INDEX idx_user_profile_hardware_level ON user_profile(hardware_level);
CREATE INDEX idx_user_profile_learning_goal ON user_profile(learning_goal);
```

## Phase 2: Docusaurus Integration

### 1. Install Better Auth Client
In your Docusaurus project:
```bash
npm install better-auth
```

### 2. Configure Better Auth Client
Create `src/utils/auth-client.ts` in your Docusaurus project:
```typescript
import { createAuthClient } from "better-auth/client";
import { reactHooks } from "better-auth/react";

export const authClient = createAuthClient({
  baseURL: process.env.AUTH_API_URL || "http://localhost:3001",
  fetchOptions: {
    // Add any custom fetch options if needed
  }
});

export const { signIn, signOut, useSession } = reactHooks(authClient);
```

### 3. Create Signup Form with Profile Collection
Create `src/components/auth/SignupForm.tsx`:
```tsx
import React, { useState } from 'react';
import { authClient } from '../../utils/auth-client';

const SignupForm = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [softwareLevel, setSoftwareLevel] = useState('Beginner');
  const [softwareInterests, setSoftwareInterests] = useState<string[]>([]);
  const [hardwareLevel, setHardwareLevel] = useState('None');
  const [hardwareExposure, setHardwareExposure] = useState<string[]>([]);
  const [learningGoal, setLearningGoal] = useState('ROS2');
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    try {
      // First, create the user account
      const userResponse = await authClient.email.signIn.email({
        email,
        password,
        callbackURL: "/dashboard" // Redirect after successful signup
      });

      if (userResponse.error) {
        setError(userResponse.error.message);
        return;
      }

      // Then, save the profile information
      const profileResponse = await fetch('/api/profile', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${userResponse.session.token}` // Assuming token-based auth
        },
        body: JSON.stringify({
          software_level: softwareLevel,
          software_interests: softwareInterests,
          hardware_level: hardwareLevel,
          hardware_exposure: hardwareExposure,
          learning_goal: learningGoal
        })
      });

      if (!profileResponse.ok) {
        throw new Error('Failed to save profile information');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label>Email:</label>
        <input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />
      </div>

      <div>
        <label>Password:</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
      </div>

      <div>
        <h3>Software Background</h3>
        <label>Software Level:</label>
        <select
          value={softwareLevel}
          onChange={(e) => setSoftwareLevel(e.target.value)}
        >
          <option value="Beginner">Beginner</option>
          <option value="Intermediate">Intermediate</option>
          <option value="Advanced">Advanced</option>
        </select>

        <label>Software Interests:</label>
        <select
          multiple
          onChange={(e) => {
            const selected = Array.from(e.target.selectedOptions, option => option.value);
            setSoftwareInterests(selected);
          }}
        >
          <option value="Python">Python</option>
          <option value="ROS2">ROS2</option>
          <option value="C++">C++</option>
          <option value="JS">JavaScript</option>
          {/* Add more options as needed */}
        </select>
      </div>

      <div>
        <h3>Hardware Background</h3>
        <label>Hardware Level:</label>
        <select
          value={hardwareLevel}
          onChange={(e) => setHardwareLevel(e.target.value)}
        >
          <option value="None">None</option>
          <option value="Basic">Basic</option>
          <option value="Intermediate">Intermediate</option>
          <option value="Advanced">Advanced</option>
        </select>

        <label>Hardware Exposure:</label>
        <select
          multiple
          onChange={(e) => {
            const selected = Array.from(e.target.selectedOptions, option => option.value);
            setHardwareExposure(selected);
          }}
        >
          <option value="Arduino">Arduino</option>
          <option value="RPi">Raspberry Pi</option>
          <option value="Sensors">Sensors</option>
          <option value="Mechanics">Mechanics</option>
          {/* Add more options as needed */}
        </select>
      </div>

      <div>
        <label>Learning Goal:</label>
        <select
          value={learningGoal}
          onChange={(e) => setLearningGoal(e.target.value)}
        >
          <option value="ROS2">ROS2</option>
          <option value="Sim">Simulation</option>
          <option value="Isaac">Isaac</option>
          <option value="VLA">VLA</option>
          <option value="Capstone">Capstone</option>
        </select>
      </div>

      {error && <div className="error">{error}</div>}

      <button type="submit">Sign Up</button>
    </form>
  );
};

export default SignupForm;
```

### 4. Create Protected Route Component
Create `src/components/guards/ProtectedRoute.tsx`:
```tsx
import React from 'react';
import { useSession } from '../../utils/auth-client';
import { Redirect } from '@docusaurus/router';

interface ProtectedRouteProps {
  children: React.ReactNode;
  fallback?: string; // Redirect path when not authenticated
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  fallback = '/signin'
}) => {
  const { data: session, isLoading } = useSession();

  if (isLoading) {
    return <div>Loading...</div>;
  }

  if (!session?.user) {
    return <Redirect to={fallback} />;
  }

  return <>{children}</>;
};

export default ProtectedRoute;
```

### 5. Create Personalization Component
Create `src/components/personalization/RecommendationEngine.tsx`:
```tsx
import React, { useEffect, useState } from 'react';
import { useSession } from '../../utils/auth-client';

interface UserProfile {
  software_level: string;
  software_interests: string[];
  hardware_level: string;
  hardware_exposure: string[];
  learning_goal: string;
}

const RecommendationEngine = () => {
  const { data: session } = useSession();
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [recommendations, setRecommendations] = useState<string[]>([]);

  useEffect(() => {
    const fetchProfile = async () => {
      if (session?.user) {
        try {
          const response = await fetch('/api/profile', {
            headers: {
              'Authorization': `Bearer ${session.token}` // Adjust based on your auth implementation
            }
          });

          if (response.ok) {
            const profileData = await response.json();
            setProfile(profileData);

            // Generate recommendations based on profile
            const newRecommendations = generateRecommendations(profileData);
            setRecommendations(newRecommendations);
          }
        } catch (error) {
          console.error('Error fetching profile:', error);
        }
      }
    };

    fetchProfile();
  }, [session]);

  const generateRecommendations = (profile: UserProfile): string[] => {
    // Logic to generate recommendations based on user profile
    const recs: string[] = [];

    if (profile.software_level === 'Beginner') {
      recs.push('Start with basic Python programming concepts');
      recs.push('Learn fundamental robotics concepts');
    } else if (profile.software_level === 'Intermediate') {
      recs.push('Explore advanced ROS2 concepts');
      recs.push('Dive into computer vision for robotics');
    } else {
      recs.push('Explore cutting-edge research in humanoid robotics');
      recs.push('Advanced AI and robotics integration');
    }

    // Add more recommendation logic based on other profile fields
    if (profile.learning_goal === 'ROS2') {
      recs.push('Complete the ROS2 fundamentals course');
      recs.push('Try the ROS2 simulation exercises');
    }

    return recs;
  };

  if (!session?.user) {
    return <div>Please sign in to see personalized recommendations.</div>;
  }

  if (!profile) {
    return <div>Loading your personalized content...</div>;
  }

  return (
    <div className="recommendations">
      <h3>Your Learning Path</h3>
      <ul>
        {recommendations.map((rec, index) => (
          <li key={index}>{rec}</li>
        ))}
      </ul>
    </div>
  );
};

export default RecommendationEngine;
```

## Phase 3: Environment Configuration

### 1. Update Docusaurus Environment
In your Docusaurus project, ensure you have the auth API URL configured in your environment:
```env
AUTH_API_URL=http://localhost:3001  # For development
# AUTH_API_URL=https://your-auth-api.com  # For production
```

### 2. CORS Configuration
In your Auth API, configure CORS to allow your Docusaurus origin:
```typescript
import cors from 'cors';

app.use(cors({
  origin: process.env.NODE_ENV === 'production'
    ? 'https://your-docusaurus-site.com'
    : 'http://localhost:3000',
  credentials: true,
}));
```

## Running the System

### 1. Start Auth API
```bash
cd auth-api
npm run dev
```

### 2. Start Docusaurus
```bash
cd docusaurus
npm run start
```

The authentication and personalization system will now be running, allowing users to register with their background information and receive personalized content recommendations.