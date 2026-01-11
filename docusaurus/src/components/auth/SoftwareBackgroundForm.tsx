import React, { useState } from 'react';

interface SoftwareBackgroundFormProps {
  initialData?: {
    softwareLevel: string;
    softwareInterests: string[];
  };
  onChange: (data: { softwareLevel: string; softwareInterests: string[] }) => void;
}

const SoftwareBackgroundForm: React.FC<SoftwareBackgroundFormProps> = ({
  initialData = { softwareLevel: 'Beginner', softwareInterests: [] },
  onChange
}) => {
  const [softwareLevel, setSoftwareLevel] = useState(initialData.softwareLevel);
  const [softwareInterests, setSoftwareInterests] = useState<string[]>(initialData.softwareInterests);

  const handleInterestChange = (interest: string) => {
    const newInterests = softwareInterests.includes(interest)
      ? softwareInterests.filter(i => i !== interest)
      : [...softwareInterests, interest];

    setSoftwareInterests(newInterests);
    onChange({ softwareLevel, softwareInterests: newInterests });
  };

  const handleLevelChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const newLevel = e.target.value;
    setSoftwareLevel(newLevel);
    onChange({ softwareLevel: newLevel, softwareInterests });
  };

  return (
    <div className="software-background-form">
      <h3>Software Background</h3>
      <div className="margin-bottom--sm">
        <label htmlFor="software-level">Software Level:</label>
        <select
          id="software-level"
          value={softwareLevel}
          onChange={handleLevelChange}
          className="form-control"
        >
          <option value="Beginner">Beginner</option>
          <option value="Intermediate">Intermediate</option>
          <option value="Advanced">Advanced</option>
        </select>
      </div>

      <div>
        <label>Software Interests:</label>
        {['Python', 'ROS2', 'C++', 'JS', 'TypeScript', 'Go', 'Rust', 'Java', 'C#'].map(interest => (
          <div key={interest} className="form-check">
            <label className="form-check-label">
              <input
                type="checkbox"
                className="form-check-input"
                checked={softwareInterests.includes(interest)}
                onChange={() => handleInterestChange(interest)}
              />
              {interest}
            </label>
          </div>
        ))}
      </div>
    </div>
  );
};

export default SoftwareBackgroundForm;