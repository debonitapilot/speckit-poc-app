import React from 'react';
import EmployeeSuggestionCard from './EmployeeSuggestionCard';

const SIMILARITY_STATUS_TEXT = {
  success: 'Similar technology matching was applied for this result.',
  unavailable: 'Similar technology matching is currently unavailable. Showing exact matches only.',
  'not-needed': 'Exact technology matches were sufficient for this result.',
};

function ResultsByTechnology({ results }) {
  if (!results || results.length === 0) {
    return null;
  }

  return (
    <div className="results-by-technology">
      <h2>Suggested Employees</h2>
      {results.map((techResult) => (
        <div key={techResult.technology} className="technology-group">
          <h3 className="technology-heading">{techResult.technology}</h3>
          {techResult.similarityStatus && (
            <p className={`similarity-status ${techResult.similarityStatus}`}>
              {SIMILARITY_STATUS_TEXT[techResult.similarityStatus]}
            </p>
          )}
          
          {techResult.suggestions.length === 0 ? (
            <p className="no-matches">
              No matching employees found for this technology
            </p>
          ) : (
            <>
              {techResult.suggestions.length < 2 && (
                <p className="few-matches-note">
                  Found {techResult.suggestions.length} match{techResult.suggestions.length === 1 ? '' : 'es'} 
                  (fewer than typical)
                </p>
              )}
              <div className="suggestions-list">
                {techResult.suggestions.map((suggestion, index) => (
                  <EmployeeSuggestionCard
                    key={`${suggestion.employeeId}-${index}`}
                    suggestion={suggestion}
                    rank={index + 1}
                  />
                ))}
              </div>
            </>
          )}
        </div>
      ))}
    </div>
  );
}

export default ResultsByTechnology;
