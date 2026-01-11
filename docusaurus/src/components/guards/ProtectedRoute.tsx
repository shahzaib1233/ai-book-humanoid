import React from 'react';
import { Redirect } from '@docusaurus/router';
import { useSession } from '../../utils/auth-client';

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
    return (
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--6 col--offset--3">
            <div className="text--center">
              <div className="margin-vert--md">Loading...</div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (!session?.user) {
    return <Redirect to={fallback} />;
  }

  return <>{children}</>;
};

export default ProtectedRoute;