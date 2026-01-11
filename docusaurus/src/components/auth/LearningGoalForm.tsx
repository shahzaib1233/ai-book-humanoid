import React, { useState } from 'react';

interface LearningGoalFormProps {
  initialData?: string;
  onChange: (goal: string) => void;
}

const LearningGoalForm: React.FC<LearningGoalFormProps> = ({
  initialData = 'ROS2',
  onChange
}) => {
  const [learningGoal, setLearningGoal] = useState(initialData);

  const handleGoalChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const newGoal = e.target.value;
    setLearningGoal(newGoal);
    onChange(newGoal);
  };

  return (
    <div className="learning-goal-form">
      <div>
        <label htmlFor="learning-goal">Primary Learning Goal:</label>
        <select
          id="learning-goal"
          value={learningGoal}
          onChange={handleGoalChange}
          className="form-control"
        >
          <option value="ROS2">ROS2 (Robot Operating System 2)</option>
          <option value="Sim">Simulation (Gazebo, Webots, etc.)</option>
          <option value="Isaac">Isaac (NVIDIA Robotics Platform)</option>
          <option value="VLA">VLA (Vision-Language-Action Models)</option>
          <option value="Capstone">Capstone Project</option>
        </select>
      </div>
    </div>
  );
};

export default LearningGoalForm;