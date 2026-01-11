import React, { useEffect, useState } from 'react';
import { useSession } from '../utils/auth-client';

interface UserProfile {
  user_id: string;
  software_level: string;
  software_interests: string[];
  hardware_level: string;
  hardware_exposure: string[];
  learning_goal: string;
  created_at: string;
  updated_at: string;
}

const ProfilePage = () => {
  const { data: session } = useSession();
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchProfile = async () => {
      if (!session?.user) {
        setLoading(false);
        return;
      }

      try {
        const response = await fetch('/api/profile', {
          headers: {
            'Authorization': `Bearer ${session.token}` // Adjust based on your auth implementation
          }
        });

        if (!response.ok) {
          throw new Error('Failed to fetch profile');
        }

        const data: UserProfile = await response.json();
        setProfile(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Error fetching profile');
      } finally {
        setLoading(false);
      }
    };

    fetchProfile();
  }, [session]);

  if (!session?.user) {
    return (
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--6 col--offset--3">
            <div className="alert alert--info" role="alert">
              Please <a href="/signin">sign in</a> to view your profile.
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (loading) {
    return (
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--6 col--offset--3">
            <div className="text--center">
              <div className="margin-vert--md">Loading profile...</div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--6 col--offset--3">
            <div className="alert alert--danger" role="alert">
              Error loading profile: {error}
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="container margin-vert--lg">
      <div className="row">
        <div className="col col--8 col--offset--2">
          <div className="card">
            <div className="card__header">
              <h2>User Profile</h2>
            </div>
            <div className="card__body">
              {profile ? (
                <div>
                  <div className="margin-bottom--md">
                    <h3>Email</h3>
                    <p>{session.user.email}</p>
                  </div>

                  <div className="margin-bottom--md">
                    <h3>Software Background</h3>
                    <p><strong>Level:</strong> {profile.software_level}</p>
                    <p><strong>Interests:</strong> {profile.software_interests.join(', ')}</p>
                  </div>

                  <div className="margin-bottom--md">
                    <h3>Hardware Background</h3>
                    <p><strong>Level:</strong> {profile.hardware_level}</p>
                    <p><strong>Exposure:</strong> {profile.hardware_exposure.join(', ')}</p>
                  </div>

                  <div className="margin-bottom--md">
                    <h3>Learning Goal</h3>
                    <p>{profile.learning_goal}</p>
                  </div>

                  <div className="margin-bottom--md">
                    <h3>Account Information</h3>
                    <p><strong>Created:</strong> {new Date(profile.created_at).toLocaleDateString()}</p>
                    <p><strong>Last Updated:</strong> {new Date(profile.updated_at).toLocaleDateString()}</p>
                  </div>
                </div>
              ) : (
                <p>No profile information available. Complete the signup process to create your profile.</p>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ProfilePage;