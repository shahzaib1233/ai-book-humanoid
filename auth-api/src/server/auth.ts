import { betterAuth } from "better-auth";
import { postgresAdapter } from "@better-auth/postgres-adapter";
import { Pool } from "pg";
import { createProfile } from "../services/profile-service";

// Create PostgreSQL connection pool
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  max: 20,
  idleTimeoutMillis: 30000,
  connectionTimeoutMillis: 2000,
});

// Initialize Better Auth with PostgreSQL adapter
export const auth = betterAuth({
  database: postgresAdapter(pool, {
    provider: "pg",
  }),
  emailAndPassword: {
    enabled: true,
    requireEmailVerification: false, // Set to true if email verification needed
    password: {
      // Configure password requirements
      minLength: 8,
      enabled: true,
    }
  },
  advanced: {
    trustHost: true,
    rateLimit: {
      // Implement rate limiting to prevent abuse
      window: 60 * 1000, // 1 minute
      max: 10, // 10 requests per minute
    },
  },
  socialProviders: {
    // Add social providers if needed
  },
  hooks: {
    createUser: async (user) => {
      // Create a default profile for the new user
      try {
        await createProfile(
          user.id,
          'Beginner', // default software level
          [], // default software interests
          'None', // default hardware level
          [], // default hardware exposure
          'ROS2' // default learning goal
        );
      } catch (error) {
        console.error('Error creating default profile for user:', error);
        // Don't throw error as it would prevent user creation
      }
    }
  }
});