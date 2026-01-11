import React from 'react';
import Link from '@docusaurus/Link';
import { useSession } from '../utils/auth-client';
import SignoutButton from '../components/auth/SignoutButton';

const AuthNavbar = () => {
  const { data: session, isLoading } = useSession();

  return (
    <div className="navbar__item navbar__items">
      {isLoading ? (
        <span>Loading...</span>
      ) : session?.user ? (
        // User is signed in
        <>
          <Link className="navbar__link" to="/profile">
            Profile
          </Link>
          <Link className="navbar__link" to="/dashboard">
            Dashboard
          </Link>
          <SignoutButton redirectUrl="/" />
        </>
      ) : (
        // User is not signed in
        <>
          <Link className="navbar__link" to="/signin">
            Sign In
          </Link>
          <Link className="navbar__link" to="/signup">
            Sign Up
          </Link>
        </>
      )}
    </div>
  );
};

export default AuthNavbar;