import React from 'react';
import RecommendationEngine from '../components/personalization/RecommendationEngine';
import ProtectedRoute from '../components/guards/ProtectedRoute';
import SignoutButton from '../components/auth/SignoutButton';

const DashboardPage = () => {
  return (
    <ProtectedRoute fallback="/signin">
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col">
            <div className="card">
              <div className="card__header">
                <h2>Dashboard</h2>
                <div className="text--right">
                  <SignoutButton redirectUrl="/signin" />
                </div>
              </div>
              <div className="card__body">
                <div className="row">
                  <div className="col col--6">
                    <h3>Welcome to Your Learning Dashboard</h3>
                    <p>Based on your profile, we've prepared personalized recommendations for you.</p>
                  </div>
                  <div className="col col--6">
                    <RecommendationEngine />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
};

export default DashboardPage;