import { createAuthClient } from "better-auth/client";
import { reactHooks } from "better-auth/react";

// Create auth client with the Auth API base URL
export const authClient = createAuthClient({
  baseURL: process.env.AUTH_API_URL || "http://localhost:3001",
  fetchOptions: {
    // Add any custom fetch options if needed
  }
});

// Export React hooks for authentication
export const { signIn, signOut, useSession } = reactHooks(authClient);