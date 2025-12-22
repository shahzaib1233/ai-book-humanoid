import React, { useState, useEffect } from 'react';

const LanguageSelector = ({ onLanguageChange, initialLanguage = 'en' }) => {
  const [selectedLanguage, setSelectedLanguage] = useState(initialLanguage);

  const languages = [
    { value: 'en', label: 'English', nativeLabel: 'English' },
    { value: 'ur', label: 'Urdu', nativeLabel: 'اردو' },
    { value: 'es', label: 'Spanish', nativeLabel: 'Español' },
    { value: 'fr', label: 'French', nativeLabel: 'Français' },
    { value: 'de', label: 'German', nativeLabel: 'Deutsch' }
  ];

  useEffect(() => {
    if (onLanguageChange) {
      onLanguageChange(selectedLanguage);
    }
  }, [selectedLanguage, onLanguageChange]);

  const handleLanguageChange = (language) => {
    setSelectedLanguage(language);
  };

  const currentLanguage = languages.find(lang => lang.value === selectedLanguage);

  return (
    <div className="language-selector">
      <h4>Select Language</h4>
      <div className="language-options">
        {languages.map((lang) => (
          <label
            key={lang.value}
            className={`language-option ${
              selectedLanguage === lang.value ? 'selected' : ''
            }`}
          >
            <input
              type="radio"
              name="language"
              value={lang.value}
              checked={selectedLanguage === lang.value}
              onChange={() => handleLanguageChange(lang.value)}
              style={{ display: 'none' }}
            />
            <div className="language-label">
              {lang.nativeLabel} <span className="language-code">({lang.value})</span>
            </div>
          </label>
        ))}
      </div>
      {selectedLanguage !== 'en' && (
        <div className="language-notice">
          <p>Note: Content translation may not be fully available for all chapters yet.</p>
        </div>
      )}
    </div>
  );
};

export default LanguageSelector;