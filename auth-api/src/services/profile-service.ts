import { pool } from "./database";

// Define UserProfile type based on the data model
export interface UserProfile {
  user_id: string;
  software_level: string;
  software_interests: string[];
  hardware_level: string;
  hardware_exposure: string[];
  learning_goal: string;
  created_at: Date;
  updated_at: Date;
}

// Create user profile during registration
export const createProfile = async (
  userId: string,
  softwareLevel: string,
  softwareInterests: string[],
  hardwareLevel: string,
  hardwareExposure: string[],
  learningGoal: string
): Promise<UserProfile | null> => {
  try {
    const query = `
      INSERT INTO user_profile (
        user_id,
        software_level,
        software_interests,
        hardware_level,
        hardware_exposure,
        learning_goal
      )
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
    `;

    const result = await pool.query(query, [
      userId,
      softwareLevel,
      JSON.stringify(softwareInterests),
      hardwareLevel,
      JSON.stringify(hardwareExposure),
      learningGoal
    ]);

    return result.rows[0] || null;
  } catch (error) {
    console.error('Error creating user profile:', error);
    throw error;
  }
};

// Get user profile by user ID
export const getProfile = async (userId: string): Promise<UserProfile | null> => {
  try {
    const query = 'SELECT * FROM user_profile WHERE user_id = $1';
    const result = await pool.query(query, [userId]);

    return result.rows[0] || null;
  } catch (error) {
    console.error('Error fetching user profile:', error);
    throw error;
  }
};

// Update user profile
export const updateProfile = async (
  userId: string,
  softwareLevel?: string,
  softwareInterests?: string[],
  hardwareLevel?: string,
  hardwareExposure?: string[],
  learningGoal?: string
): Promise<UserProfile | null> => {
  try {
    const fields: string[] = [];
    const values: any[] = [];
    let paramIndex = 2;

    if (softwareLevel !== undefined) {
      fields.push(`software_level = $${paramIndex}`);
      values.push(softwareLevel);
      paramIndex++;
    }
    if (softwareInterests !== undefined) {
      fields.push(`software_interests = $${paramIndex}`);
      values.push(JSON.stringify(softwareInterests));
      paramIndex++;
    }
    if (hardwareLevel !== undefined) {
      fields.push(`hardware_level = $${paramIndex}`);
      values.push(hardwareLevel);
      paramIndex++;
    }
    if (hardwareExposure !== undefined) {
      fields.push(`hardware_exposure = $${paramIndex}`);
      values.push(JSON.stringify(hardwareExposure));
      paramIndex++;
    }
    if (learningGoal !== undefined) {
      fields.push(`learning_goal = $${paramIndex}`);
      values.push(learningGoal);
      paramIndex++;
    }

    if (fields.length === 0) {
      return await getProfile(userId);
    }

    const query = `
      UPDATE user_profile
      SET ${fields.join(', ')}, updated_at = CURRENT_TIMESTAMP
      WHERE user_id = $1
      RETURNING *
    `;

    values.unshift(userId); // Add userId as first parameter

    const result = await pool.query(query, values);
    return result.rows[0] || null;
  } catch (error) {
    console.error('Error updating user profile:', error);
    throw error;
  }
};