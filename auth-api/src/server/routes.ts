import express from 'express';
import { auth } from './auth';
import { createProfile, getProfile, updateProfile } from '../services/profile-service';

const router = express.Router();

// Get user profile
router.get('/api/profile', auth.middleware, async (req, res) => {
  try {
    const userId = (req as any).session.user.id;
    const profile = await getProfile(userId);

    if (!profile) {
      // Create a default profile if none exists
      const defaultProfile = await createProfile(
        userId,
        'Beginner',
        [],
        'None',
        [],
        'ROS2'
      );
      res.json(defaultProfile);
      return;
    }

    res.json(profile);
  } catch (error) {
    console.error('Error fetching profile:', error);
    res.status(500).json({ error: { code: 'SERVER_ERROR', message: 'Internal server error' } });
  }
});

// Create or update user profile
router.post('/api/profile', auth.middleware, async (req, res) => {
  try {
    const userId = (req as any).session.user.id;
    const { software_level, software_interests, hardware_level, hardware_exposure, learning_goal } = req.body;

    // Validate required fields
    if (!software_level || !hardware_level || !learning_goal) {
      return res.status(400).json({
        error: {
          code: 'INVALID_INPUT',
          message: 'Missing required profile fields: software_level, hardware_level, learning_goal'
        }
      });
    }

    // Validate field values
    const validSoftwareLevels = ['Beginner', 'Intermediate', 'Advanced'];
    const validHardwareLevels = ['None', 'Basic', 'Intermediate', 'Advanced'];
    const validLearningGoals = ['ROS2', 'Sim', 'Isaac', 'VLA', 'Capstone'];

    if (!validSoftwareLevels.includes(software_level)) {
      return res.status(400).json({
        error: {
          code: 'INVALID_INPUT',
          message: `software_level must be one of: ${validSoftwareLevels.join(', ')}`
        }
      });
    }

    if (!validHardwareLevels.includes(hardware_level)) {
      return res.status(400).json({
        error: {
          code: 'INVALID_INPUT',
          message: `hardware_level must be one of: ${validHardwareLevels.join(', ')}`
        }
      });
    }

    if (!validLearningGoals.includes(learning_goal)) {
      return res.status(400).json({
        error: {
          code: 'INVALID_INPUT',
          message: `learning_goal must be one of: ${validLearningGoals.join(', ')}`
        }
      });
    }

    const profile = await updateProfile(
      userId,
      software_level,
      software_interests || [],
      hardware_level,
      hardware_exposure || [],
      learning_goal
    );

    res.json(profile);
  } catch (error) {
    console.error('Error updating profile:', error);
    res.status(500).json({ error: { code: 'SERVER_ERROR', message: 'Internal server error' } });
  }
});

// Get personalized recommendations
router.get('/api/recommendations', auth.middleware, async (req, res) => {
  try {
    const userId = (req as any).session.user.id;
    const profile = await getProfile(userId);

    if (!profile) {
      return res.status(404).json({ error: { code: 'PROFILE_NOT_FOUND', message: 'User profile not found' } });
    }

    // Generate recommendations based on profile
    const recommendations: string[] = [];

    // Add recommendations based on software level
    if (profile.software_level === 'Beginner') {
      recommendations.push('Start with basic Python programming concepts');
      recommendations.push('Learn fundamental robotics concepts');
      recommendations.push('Complete the Introduction to Robotics course');
    } else if (profile.software_level === 'Intermediate') {
      recommendations.push('Explore advanced ROS2 concepts');
      recommendations.push('Dive into computer vision for robotics');
      recommendations.push('Study path planning and navigation algorithms');
    } else {
      recommendations.push('Explore cutting-edge research in humanoid robotics');
      recommendations.push('Advanced AI and robotics integration');
      recommendations.push('Research latest papers in AI robotics');
    }

    // Add recommendations based on learning goal
    if (profile.learning_goal === 'ROS2') {
      recommendations.push('Complete the ROS2 fundamentals course');
      recommendations.push('Try the ROS2 simulation exercises');
      recommendations.push('Build your first ROS2 package');
    } else if (profile.learning_goal === 'Sim') {
      recommendations.push('Explore simulation environments for robotics');
      recommendations.push('Learn Gazebo or Webots simulation tools');
      recommendations.push('Try physics-based simulation challenges');
    } else if (profile.learning_goal === 'Isaac') {
      recommendations.push('Get started with NVIDIA Isaac robotics platform');
      recommendations.push('Explore Isaac Sim for robotics simulation');
      recommendations.push('Try NVIDIA Isaac tutorials');
    } else if (profile.learning_goal === 'VLA') {
      recommendations.push('Learn about Vision-Language-Action models');
      recommendations.push('Explore multimodal AI for robotics');
      recommendations.push('Study recent VLA research papers');
    } else if (profile.learning_goal === 'Capstone') {
      recommendations.push('Start your final project integrating all concepts');
      recommendations.push('Plan your comprehensive robotics application');
      recommendations.push('Review all previous modules before starting');
    }

    // Add recommendations based on hardware level
    if (profile.hardware_level === 'None' || profile.hardware_level === 'Basic') {
      recommendations.push('Start with simulation before moving to hardware');
      recommendations.push('Learn hardware fundamentals');
    } else if (profile.hardware_level === 'Intermediate') {
      recommendations.push('Try more complex hardware implementations');
      recommendations.push('Connect your code to physical robots');
    } else {
      recommendations.push('Tackle advanced hardware challenges');
      recommendations.push('Implement complex multi-robot systems');
    }

    res.json({
      recommendations,
      user_profile: {
        software_level: profile.software_level,
        hardware_level: profile.hardware_level,
        learning_goal: profile.learning_goal
      },
      updatedAt: new Date().toISOString()
    });
  } catch (error) {
    console.error('Error generating recommendations:', error);
    res.status(500).json({ error: { code: 'SERVER_ERROR', message: 'Internal server error' } });
  }
});

// Password reset endpoint (task T057)
router.post('/api/auth/reset-password', async (req, res) => {
  try {
    // This would typically use Better Auth's built-in password reset
    // For now, we'll return a message indicating the feature
    res.status(501).json({
      error: {
        code: 'NOT_IMPLEMENTED',
        message: 'Password reset functionality is not yet implemented'
      }
    });
  } catch (error) {
    console.error('Error in password reset:', error);
    res.status(500).json({ error: { code: 'SERVER_ERROR', message: 'Internal server error' } });
  }
});

// Email verification endpoint (task T058)
router.post('/api/auth/verify-email', async (req, res) => {
  try {
    // This would typically use Better Auth's built-in email verification
    res.status(501).json({
      error: {
        code: 'NOT_IMPLEMENTED',
        message: 'Email verification functionality is not yet implemented'
      }
    });
  } catch (error) {
    console.error('Error in email verification:', error);
    res.status(500).json({ error: { code: 'SERVER_ERROR', message: 'Internal server error' } });
  }
});

export default router;