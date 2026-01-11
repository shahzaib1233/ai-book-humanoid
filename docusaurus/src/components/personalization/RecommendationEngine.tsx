import React, { useEffect, useState } from 'react';
import { useSession } from '../../utils/auth-client';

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

interface RecommendationData {
  recommendations: string[];
  updatedAt: string;
}

const RecommendationEngine: React.FC = () => {
  const { data: session } = useSession();
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [recommendations, setRecommendations] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchRecommendations = async () => {
      if (!session?.user) {
        setLoading(false);
        return;
      }

      try {
        const response = await fetch('/api/recommendations', {
          headers: {
            'Authorization': `Bearer ${session.token}` // Adjust based on your auth implementation
          }
        });

        if (!response.ok) {
          throw new Error('Failed to fetch recommendations');
        }

        const data: RecommendationData = await response.json();
        setRecommendations(data.recommendations);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Error fetching recommendations');
      } finally {
        setLoading(false);
      }
    };

    fetchRecommendations();
  }, [session]);

  if (!session?.user) {
    return (
      <div className="alert alert--info" role="alert">
        Please <a href="/signin">sign in</a> to see personalized recommendations.
      </div>
    );
  }

  if (loading) {
    return (
      <div className="margin-vert--md">
        <div className="text--center">Loading your personalized content...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="alert alert--danger" role="alert">
        Error loading recommendations: {error}
      </div>
    );
  }

  return (
    <div className="recommendations-container">
      <h3>Your Learning Path</h3>
      {recommendations.length > 0 ? (
        <ul className="margin-bottom--md">
          {recommendations.map((rec, index) => (
            <li key={index} className="margin-bottom--sm">
              {rec}
            </li>
          ))}
        </ul>
      ) : (
        <p>No recommendations available. Update your profile to get personalized suggestions.</p>
      )}
    </div>
  );
};

export default RecommendationEngine;