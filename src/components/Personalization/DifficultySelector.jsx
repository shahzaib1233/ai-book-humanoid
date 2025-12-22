import React, { useState, useEffect } from 'react';

const DifficultySelector = ({ onDifficultyChange, initialDifficulty = 'intermediate' }) => {
  const [selectedDifficulty, setSelectedDifficulty] = useState(initialDifficulty);

  const difficultyLevels = [
    { value: 'beginner', label: 'Beginner', description: 'Basic concepts, minimal prerequisites' },
    { value: 'intermediate', label: 'Intermediate', description: 'Moderate background knowledge expected' },
    { value: 'advanced', label: 'Advanced', description: 'Expert-level understanding required' }
  ];

  useEffect(() => {
    if (onDifficultyChange) {
      onDifficultyChange(selectedDifficulty);
    }
  }, [selectedDifficulty, onDifficultyChange]);

  const handleDifficultyChange = (difficulty) => {
    setSelectedDifficulty(difficulty);
  };

  return (
    <div className="difficulty-selector">
      <h4>Select Content Difficulty</h4>
      <div className="difficulty-options">
        {difficultyLevels.map((level) => (
          <label
            key={level.value}
            className={`difficulty-option ${
              selectedDifficulty === level.value ? 'selected' : ''
            }`}
          >
            <input
              type="radio"
              name="difficulty"
              value={level.value}
              checked={selectedDifficulty === level.value}
              onChange={() => handleDifficultyChange(level.value)}
              style={{ display: 'none' }}
            />
            <div className="difficulty-header">
              <span className="difficulty-label">{level.label}</span>
            </div>
            <div className="difficulty-description">
              {level.description}
            </div>
          </label>
        ))}
      </div>
    </div>
  );
};

export default DifficultySelector;