import React from 'react';
import Navbar from '@theme-original/Navbar';
import Link from '@docusaurus/Link';
import { useSession } from '../utils/auth-client';
import SignoutButton from '../components/auth/SignoutButton';

// Custom Navbar that extends the default Docusaurus Navbar
// This allows for authentication-aware navigation
function CustomNavbar(props) {
  const { data: session, isLoading } = useSession();

  // Create auth items that will be added to the navbar
  const authItems = (
    <div className="navbar__item">
      {isLoading ? (
        <span>Loading...</span>
      ) : session?.user ? (
        // User is signed in
        <>
          <Link className="navbar__link" to="/profile" style={{marginRight: '1rem'}}>
            {session.user.email?.split('@')[0] || 'Profile'}
          </Link>
          <Link className="navbar__link" to="/dashboard" style={{marginRight: '1rem'}}>
            Dashboard
          </Link>
          <SignoutButton redirectUrl="/" />
        </>
      ) : (
        // User is not signed in
        <>
          <Link className="navbar__link" to="/signin" style={{marginRight: '1rem'}}>
            Sign In
          </Link>
          <Link className="button button--primary" to="/signup">
            Sign Up
          </Link>
        </>
      )}
    </div>
  );

  return (
    <>
      <Navbar {...props} />
      {/* Add the auth items to the navbar */}
      <div style={{
        position: 'absolute',
        right: '1rem',
        top: '50%',
        transform: 'translateY(-50%)',
        display: 'flex',
        alignItems: 'center',
        gap: '1rem'
      }}>
        {authItems}
      </div>
    </>
  );
}

export default CustomNavbar;