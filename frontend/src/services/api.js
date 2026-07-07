const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

function normalizeSuggestion(suggestion) {
  return {
    ...suggestion,
    matchedVia: suggestion.matchedVia ?? null,
    similarityReason: suggestion.similarityReason ?? null,
  };
}

function normalizeTechnologyResult(result) {
  return {
    ...result,
    similarityStatus: result.similarityStatus ?? 'not-needed',
    suggestions: (result.suggestions || []).map(normalizeSuggestion),
  };
}

export const api = {
  async getSuggestions(technologies) {
    const response = await fetch(`${API_BASE_URL}/api/suggestions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ technologies }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    const payload = await response.json();
    return {
      ...payload,
      results: (payload.results || []).map(normalizeTechnologyResult),
    };
  },
};
