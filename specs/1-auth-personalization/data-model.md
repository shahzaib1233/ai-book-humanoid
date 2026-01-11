# Data Model: Auth + Personalization

## Overview
This document defines the data model for the authentication and personalization system, including both Better Auth's default tables and custom user profile tables.

## User Entity
**Description**: Core user account information managed by Better Auth
**Fields**:
- `id` (string): Unique user identifier (UUID)
- `email` (string): User's email address (unique, validated)
- `email_verified` (boolean): Whether email has been verified
- `password` (string): Hashed password (managed by Better Auth)
- `created_at` (timestamp): Account creation timestamp
- `updated_at` (timestamp): Last update timestamp

**Validation Rules**:
- Email must be valid email format
- Email must be unique across all users
- Password must meet security requirements (min 8 chars, complexity)

## UserProfile Entity
**Description**: User background information for personalization
**Fields**:
- `user_id` (string): Foreign key to User (UUID, primary key)
- `software_level` (string): Software experience level (Beginner, Intermediate, Advanced)
- `software_interests` (jsonb): Array of software technologies of interest (Python, ROS2, C++, JS, etc.)
- `hardware_level` (string): Hardware experience level (None, Basic, Intermediate, Advanced)
- `hardware_exposure` (jsonb): Array of hardware technologies with experience (Arduino, RPi, Sensors, Mechanics)
- `learning_goal` (string): Primary learning goal (ROS2, Sim, Isaac, VLA, Capstone)
- `created_at` (timestamp): Profile creation timestamp
- `updated_at` (timestamp): Last profile update timestamp

**Validation Rules**:
- `user_id` must reference an existing User
- `software_level` must be one of the allowed values
- `hardware_level` must be one of the allowed values
- `learning_goal` must be one of the allowed values
- `software_interests` and `hardware_exposure` must be valid arrays

## Relationships
- **User → UserProfile**: One-to-one relationship (each user has one profile)
- **Foreign Key Constraint**: UserProfile.user_id references User.id with cascade updates

## State Transitions
- **User Registration**: User entity created → UserProfile entity created with submitted background data
- **Profile Update**: UserProfile entity updated with new background information
- **Account Deletion**: Both User and UserProfile entities deleted (if implemented)

## Database Schema

```sql
-- Better Auth tables (managed by Better Auth)
-- These are created by Better Auth's migration process:
-- users, accounts, sessions, verification_tokens

-- Custom user profile table
CREATE TABLE user_profile (
    user_id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    software_level VARCHAR(20) CHECK (software_level IN ('Beginner', 'Intermediate', 'Advanced')),
    software_interests JSONB,
    hardware_level VARCHAR(20) CHECK (hardware_level IN ('None', 'Basic', 'Intermediate', 'Advanced')),
    hardware_exposure JSONB,
    learning_goal VARCHAR(20) CHECK (learning_goal IN ('ROS2', 'Sim', 'Isaac', 'VLA', 'Capstone')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX idx_user_profile_software_level ON user_profile(software_level);
CREATE INDEX idx_user_profile_hardware_level ON user_profile(hardware_level);
CREATE INDEX idx_user_profile_learning_goal ON user_profile(learning_goal);
```

## Access Patterns
1. **Profile Creation**: INSERT into user_profile when user registers
2. **Profile Retrieval**: SELECT from user_profile WHERE user_id = $1
3. **Profile Update**: UPDATE user_profile SET fields WHERE user_id = $1
4. **Personalization Queries**: Various SELECT queries based on profile fields for recommendation engine