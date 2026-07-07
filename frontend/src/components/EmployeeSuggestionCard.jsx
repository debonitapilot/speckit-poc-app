import React from 'react';

const MATCH_TYPE_LABELS = {
  'exact-primary': 'Exact Primary Skill',
  'exact-secondary': 'Exact Secondary Skill',
  'similar-primary': 'Similar Primary Skill',
  'similar-secondary': 'Similar Secondary Skill',
};

function EmployeeSuggestionCard({ suggestion, rank }) {
  const label = MATCH_TYPE_LABELS[suggestion.matchType] || 'Skill Match';

  return (
    <div className="employee-card">
      <div className="rank-badge">#{rank}</div>
      <div className="employee-info">
        <h4 className="employee-name">{suggestion.name}</h4>
        <p className="employee-id">ID: {suggestion.employeeId}</p>
        <div className="match-info">
          <span className={`match-type-badge ${suggestion.matchType}`}>
            {label}
          </span>
          <span className="matched-skill">
            Matched: <strong>{suggestion.matchedSkill}</strong>
          </span>
          {suggestion.matchedVia && (
            <span className="matched-via">
              Via: <strong>{suggestion.matchedVia}</strong>
            </span>
          )}
        </div>
        {suggestion.similarityReason && (
          <p className="similarity-reason">{suggestion.similarityReason}</p>
        )}
      </div>
    </div>
  );
}

export default EmployeeSuggestionCard;
