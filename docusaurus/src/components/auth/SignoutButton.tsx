import React from 'react';
import { useHistory } from '@docusaurus/router';
import { signOut } from '../../utils/auth-client';

interface SignoutButtonProps {
  children?: React.ReactNode;
  redirectUrl?: string;
}

const SignoutButton: React.FC<SignoutButtonProps> = ({
  children = 'Sign Out',
  redirectUrl = '/'
}) => {
  const history = useHistory();

  const handleSignOut = async () => {
    try {
      await signOut();
      history.push(redirectUrl);
    } catch (error) {
      console.error('Error signing out:', error);
    }
  };

  return (
    <button
      className="button button--secondary"
      onClick={handleSignOut}
    >
      {children}
    </button>
  );
};

export default SignoutButton;