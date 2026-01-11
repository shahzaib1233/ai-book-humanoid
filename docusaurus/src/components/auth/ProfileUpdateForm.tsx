import React, { useState, useEffect } from 'react';
import { useSession } from '../../utils/auth-client';

interface ProfileData {
  software_level: string;
  software_interests: string[];
  hardware_level: string;
  hardware_exposure: string[];
  learning_goal: string;
}

interface ProfileUpdateFormProps {
  onProfileUpdate?: () => void;
}

const ProfileUpdateForm: React.FC<ProfileUpdateFormProps> = ({ onProfileUpdate }) => {
  const { data: session } = useSession();
  const [profile, setProfile] = useState<ProfileData>({
    software_level: 'Beginner',
    software_interests: [],
    hardware_level: 'None',
    hardware_exposure: [],
    learning_goal: 'ROS2'
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchCurrentProfile = async () => {
      if (!session?.user) return;

      try {
        const response = await fetch('/api/profile', {
          headers: {
            'Authorization': `Bearer ${session.token}`
          }
        });

        if (response.ok) {
          const data = await response.json();
          setProfile({
            software_level: data.software_level,
            software_interests: data.software_interests || [],
            hardware_level: data.hardware_level,
            hardware_exposure: data.hardware_exposure || [],
            learning_goal: data.learning_goal
          });
        }
      } catch (err) {
        console.error('Error fetching profile:', err);
      }
    };

    fetchCurrentProfile();
  }, [session]);

  const handleSoftwareInterestChange = (interest: string) => {
    setProfile(prev => ({
      ...prev,
      software_interests: prev.software_interests.includes(interest)
        ? prev.software_interests.filter(i => i !== interest)
        : [...prev.software_interests, interest]
    }));
  };

  const handleHardwareExposureChange = (exposure: string) => {
    setProfile(prev => ({
      ...prev,
      hardware_exposure: prev.hardware_exposure.includes(exposure)
        ? prev.hardware_exposure.filter(i => i !== exposure)
        : [...prev.hardware_exposure, exposure]
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      const response = await fetch('/api/profile', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${session?.token || ''}`
        },
        body: JSON.stringify(profile)
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error?.message || 'Failed to update profile');
      }

      if (onProfileUpdate) {
        onProfileUpdate();
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error updating profile');
    } finally {
      setLoading(false);
    }
  };

  if (!session?.user) {
    return (
      <div className="alert alert--info" role="alert">
        Please <a href="/signin">sign in</a> to update your profile.
      </div>
    );
  }

  return (
    <div className="profile-update-form">
      {error && (
        <div className="alert alert--danger" role="alert">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        <div className="margin-bottom--md">
          <h3>Software Background</h3>
          <div className="margin-bottom--sm">
            <label>Software Level:</label>
            <select
              value={profile.software_level}
              onChange={(e) => setProfile(prev => ({ ...prev, software_level: e.target.value }))}
              className="form-control"
              disabled={loading}
            >
              <option value="Beginner">Beginner</option>
              <option value="Intermediate">Intermediate</option>
              <option value="Advanced">Advanced</option>
            </select>
          </div>

          <div>
            <label>Software Interests:</label>
            {['Python', 'ROS2', 'C++', 'JS', 'TypeScript', 'Go'].map(interest => (
              <div key={interest} className="form-check">
                <label className="form-check-label">
                  <input
                    type="checkbox"
                    className="form-check-input"
                    checked={profile.software_interests.includes(interest)}
                    onChange={() => handleSoftwareInterestChange(interest)}
                    disabled={loading}
                  />
                  {interest}
                </label>
              </div>
            ))}
          </div>
        </div>

        <div className="margin-bottom--md">
          <h3>Hardware Background</h3>
          <div className="margin-bottom--sm">
            <label>Hardware Level:</label>
            <select
              value={profile.hardware_level}
              onChange={(e) => setProfile(prev => ({ ...prev, hardware_level: e.target.value }))}
              className="form-control"
              disabled={loading}
            >
              <option value="None">None</option>
              <option value="Basic">Basic</option>
              <option value="Intermediate">Intermediate</option>
              <option value="Advanced">Advanced</option>
            </select>
          </div>

          <div>
            <label>Hardware Exposure:</label>
            {['Arduino', 'RPi', 'Sensors', 'Mechanics', 'Actuators', 'PCB'].map(exposure => (
              <div key={exposure} className="form-check">
                <label className="form-check-label">
                  <input
                    type="checkbox"
                    className="form-check-input"
                    checked={profile.hardware_exposure.includes(exposure)}
                    onChange={() => handleHardwareExposureChange(exposure)}
                    disabled={loading}
                  />
                  {exposure}
                </label>
              </div>
            ))}
          </div>
        </div>

        <div className="margin-bottom--md">
          <label>Learning Goal:</label>
          <select
            value={profile.learning_goal}
            onChange={(e) => setProfile(prev => ({ ...prev, learning_goal: e.target.value }))}
            className="form-control"
            disabled={loading}
          >
            <option value="ROS2">ROS2</option>
            <option value="Sim">Simulation</option>
            <option value="Isaac">Isaac</option>
            <option value="VLA">VLA (Vision-Language-Action)</option>
            <option value="Capstone">Capstone Project</option>
          </select>
        </div>

        <div className="margin-bottom--md">
          <button
            type="submit"
            className="button button--primary"
            disabled={loading}
          >
            {loading ? 'Updating...' : 'Update Profile'}
          </button>
        </div>
      </form>
    </div>
  );
};

export default ProfileUpdateForm;