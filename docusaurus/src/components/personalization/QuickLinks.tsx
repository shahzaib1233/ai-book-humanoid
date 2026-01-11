import React from 'react';

interface QuickLinksProps {
  learningGoal?: string;
}

const QuickLinks: React.FC<QuickLinksProps> = ({ learningGoal = 'ROS2' }) => {
  const getLinks = () => {
    switch (learningGoal) {
      case 'ROS2':
        return [
          { title: 'ROS2 Fundamentals', url: '/docs/ros2/fundamentals' },
          { title: 'ROS2 Navigation', url: '/docs/ros2/navigation' },
          { title: 'ROS2 Simulation', url: '/docs/ros2/simulation' },
        ];
      case 'Sim':
        return [
          { title: 'Gazebo Simulation', url: '/docs/simulation/gazebo' },
          { title: 'Webots Tutorial', url: '/docs/simulation/webots' },
          { title: 'Simulation Best Practices', url: '/docs/simulation/best-practices' },
        ];
      case 'Isaac':
        return [
          { title: 'Isaac SDK Overview', url: '/docs/isaac/sdk' },
          { title: 'Isaac Sim Guide', url: '/docs/isaac/sim' },
          { title: 'NVIDIA Robotics', url: '/docs/isaac/nvidia' },
        ];
      case 'VLA':
        return [
          { title: 'Vision-Language Models', url: '/docs/vla/models' },
          { title: 'Action Recognition', url: '/docs/vla/action-recognition' },
          { title: 'Multimodal Learning', url: '/docs/vla/multimodal' },
        ];
      case 'Capstone':
        return [
          { title: 'Project Planning', url: '/docs/capstone/planning' },
          { title: 'Implementation Guide', url: '/docs/capstone/implementation' },
          { title: 'Final Review', url: '/docs/capstone/review' },
        ];
      default:
        return [
          { title: 'Getting Started', url: '/docs/getting-started' },
          { title: 'Basic Concepts', url: '/docs/concepts' },
          { title: 'Tutorials', url: '/docs/tutorials' },
        ];
    }
  };

  const links = getLinks();

  return (
    <div className="quick-links">
      <h3>Quick Links</h3>
      <ul>
        {links.map((link, index) => (
          <li key={index} className="margin-bottom--sm">
            <a href={link.url}>{link.title}</a>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default QuickLinks;