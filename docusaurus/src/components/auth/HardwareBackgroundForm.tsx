import React, { useState } from 'react';

interface HardwareBackgroundFormProps {
  initialData?: {
    hardwareLevel: string;
    hardwareExposure: string[];
  };
  onChange: (data: { hardwareLevel: string; hardwareExposure: string[] }) => void;
}

const HardwareBackgroundForm: React.FC<HardwareBackgroundFormProps> = ({
  initialData = { hardwareLevel: 'None', hardwareExposure: [] },
  onChange
}) => {
  const [hardwareLevel, setHardwareLevel] = useState(initialData.hardwareLevel);
  const [hardwareExposure, setHardwareExposure] = useState<string[]>(initialData.hardwareExposure);

  const handleExposureChange = (exposure: string) => {
    const newExposure = hardwareExposure.includes(exposure)
      ? hardwareExposure.filter(i => i !== exposure)
      : [...hardwareExposure, exposure];

    setHardwareExposure(newExposure);
    onChange({ hardwareLevel, hardwareExposure: newExposure });
  };

  const handleLevelChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const newLevel = e.target.value;
    setHardwareLevel(newLevel);
    onChange({ hardwareLevel: newLevel, hardwareExposure });
  };

  return (
    <div className="hardware-background-form">
      <h3>Hardware Background</h3>
      <div className="margin-bottom--sm">
        <label htmlFor="hardware-level">Hardware Level:</label>
        <select
          id="hardware-level"
          value={hardwareLevel}
          onChange={handleLevelChange}
          className="form-control"
        >
          <option value="None">None</option>
          <option value="Basic">Basic</option>
          <option value="Intermediate">Intermediate</option>
          <option value="Advanced">Advanced</option>
        </select>
      </div>

      <div>
        <label>Hardware Exposure:</label>
        {['Arduino', 'RPi', 'Sensors', 'Mechanics', 'Actuators', 'PCB', 'FPGA', 'Microcontrollers', 'Embedded Systems'].map(exposure => (
          <div key={exposure} className="form-check">
            <label className="form-check-label">
              <input
                type="checkbox"
                className="form-check-input"
                checked={hardwareExposure.includes(exposure)}
                onChange={() => handleExposureChange(exposure)}
              />
              {exposure}
            </label>
          </div>
        ))}
      </div>
    </div>
  );
};

export default HardwareBackgroundForm;