import React, { useState } from 'react';
import { parseTechnologies } from '../services/techParser';
import { api } from '../services/api';
import ResultsByTechnology from '../components/ResultsByTechnology';

function LandingPage() {
  const [input, setInput] = useState('');
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setResults(null);

    const technologies = parseTechnologies(input);

    if (technologies.length === 0) {
      setError('Please enter at least one technology');
      return;
    }

    setLoading(true);
    try {
      const data = await api.getSuggestions(technologies);
      setResults(data.results);
    } catch (err) {
      setError('Failed to fetch suggestions. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="landing-page">
      <a className="skip-link" href="#suggestion-form">Skip to form</a>

      <header className="site-header" role="banner">
        <div className="brand-strip">Talent Ops Workspace</div>
        <div className="header-content">
          <p className="eyebrow">Staffing Intelligence</p>
          <h1>Employee Suggestions</h1>
          <p className="subtitle">Match project technologies with ranked employee recommendations in seconds.</p>
        </div>
      </header>

      <main className="main-content" id="suggestion-form">
        <form className="search-form" onSubmit={handleSubmit}>
          <label htmlFor="tech-input" className="form-label">
            Enter technologies needed for your project
            <span className="hint">(comma or newline separated)</span>
          </label>
          <textarea
            id="tech-input"
            className="tech-input"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="e.g., React, Python, AWS"
            rows={4}
            aria-describedby={error ? 'error-message' : undefined}
          />
          
          {error && (
            <div id="error-message" className="error-message" role="alert">
              {error}
            </div>
          )}

          <button 
            type="submit" 
            className="submit-button"
            disabled={loading}
          >
            {loading ? 'Searching...' : 'Find Employees'}
          </button>
        </form>

        {results && (
          <div className="results-section">
            <ResultsByTechnology results={results} />
          </div>
        )}
      </main>

      <footer className="site-footer" role="contentinfo">
        <div className="footer-grid">
          <div>
            <h2>Delivery Support</h2>
            <p>Use this workspace to quickly shortlist available talent for incoming project needs.</p>
          </div>
          <div>
            <h2>Need Help?</h2>
            <ul className="footer-links">
              <li><a href="#suggestion-form">Request Suggestions</a></li>
              <li><a href="#">Match Guidelines</a></li>
              <li><a href="#">Support Desk</a></li>
            </ul>
          </div>
        </div>
        <p className="footer-note">Employee Suggestion App v1 · Internal Planning Tool</p>
      </footer>
    </div>
  );
}

export default LandingPage;
