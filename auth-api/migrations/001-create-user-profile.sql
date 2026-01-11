-- Migration: Create user_profile table for personalization data

-- Custom user profile table
CREATE TABLE IF NOT EXISTS user_profile (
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
CREATE INDEX IF NOT EXISTS idx_user_profile_software_level ON user_profile(software_level);
CREATE INDEX IF NOT EXISTS idx_user_profile_hardware_level ON user_profile(hardware_level);
CREATE INDEX IF NOT EXISTS idx_user_profile_learning_goal ON user_profile(learning_goal);

-- Comment on the table and columns
COMMENT ON TABLE user_profile IS 'Stores user background information for personalization';
COMMENT ON COLUMN user_profile.user_id IS 'Foreign key to Better Auth users table';
COMMENT ON COLUMN user_profile.software_level IS 'User software experience level';
COMMENT ON COLUMN user_profile.software_interests IS 'Array of software technologies user is interested in';
COMMENT ON COLUMN user_profile.hardware_level IS 'User hardware experience level';
COMMENT ON COLUMN user_profile.hardware_exposure IS 'Array of hardware technologies user has experience with';
COMMENT ON COLUMN user_profile.learning_goal IS 'User primary learning goal';