import React, { useState } from 'react';
import { useHistory } from '@docusaurus/router';
import { authClient } from '../utils/auth-client';

const SignupPage = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [softwareLevel, setSoftwareLevel] = useState('Beginner');
  const [softwareInterests, setSoftwareInterests] = useState<string[]>([]);
  const [hardwareLevel, setHardwareLevel] = useState('None');
  const [hardwareExposure, setHardwareExposure] = useState<string[]>([]);
  const [learningGoal, setLearningGoal] = useState('ROS2');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const history = useHistory();

  const handleSoftwareInterestChange = (interest: string) => {
    setSoftwareInterests(prev =>
      prev.includes(interest)
        ? prev.filter(i => i !== interest)
        : [...prev, interest]
    );
  };

  const handleHardwareExposureChange = (exposure: string) => {
    setHardwareExposure(prev =>
      prev.includes(exposure)
        ? prev.filter(i => i !== exposure)
        : [...prev, exposure]
    );
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      // First, create the user account
      const userResponse = await authClient.email.password.signIn.email({
        email,
        password,
        callbackURL: "/dashboard" // Redirect after successful signup
      });

      if (userResponse.error) {
        setError(userResponse.error.message || 'An error occurred during signup');
        setLoading(false);
        return;
      }

      // Then, save the profile information
      const profileResponse = await fetch('/api/profile', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${userResponse.session?.token || ''}` // Using session token if available
        },
        body: JSON.stringify({
          software_level: softwareLevel,
          software_interests: softwareInterests,
          hardware_level: hardwareLevel,
          hardware_exposure: hardwareExposure,
          learning_goal: learningGoal
        })
      });

      if (!profileResponse.ok) {
        const errorData = await profileResponse.json();
        throw new Error(errorData.error?.message || 'Failed to save profile information');
      }

      // Redirect to dashboard or home after successful signup
      history.push('/dashboard');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred during signup');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container margin-vert--lg">
      <div className="row">
        <div className="col col--6 col--offset--3">
          <div className="card">
            <div className="card__header">
              <h2>Create Your Account</h2>
            </div>
            <div className="card__body">
              {error && (
                <div className="alert alert--danger" role="alert">
                  {error}
                </div>
              )}

              <form onSubmit={handleSubmit}>
                <div className="margin-bottom--md">
                  <label htmlFor="email">Email:</label>
                  <input
                    type="email"
                    id="email"
                    className="form-control"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    required
                    disabled={loading}
                  />
                </div>

                <div className="margin-bottom--md">
                  <label htmlFor="password">Password:</label>
                  <input
                    type="password"
                    id="password"
                    className="form-control"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                    disabled={loading}
                  />
                </div>

                <div className="margin-bottom--md">
                  <h3>Software Background</h3>
                  <div className="margin-bottom--sm">
                    <label>Software Level:</label>
                    <select
                      value={softwareLevel}
                      onChange={(e) => setSoftwareLevel(e.target.value)}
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
                            checked={softwareInterests.includes(interest)}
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
                      value={hardwareLevel}
                      onChange={(e) => setHardwareLevel(e.target.value)}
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
                            checked={hardwareExposure.includes(exposure)}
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
                    value={learningGoal}
                    onChange={(e) => setLearningGoal(e.target.value)}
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
                    className="button button--primary button--block"
                    disabled={loading}
                  >
                    {loading ? 'Creating Account...' : 'Sign Up'}
                  </button>
                </div>
              </form>
            </div>
            <div className="card__footer">
              <p>
                Already have an account? <a href="/signin">Sign in here</a>
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SignupPage;