# Employee Suggestions - Project Documentation

## Overview
A web application that suggests employees for projects based on required technologies. Built with React frontend and FastAPI backend, with an in-memory employee database and OpenAI-assisted similar-technology expansion.

## Architecture
- **Frontend**: React 18 + Vite (TypeScript optional, using JSX)
- **Backend**: Python 3.11+ with FastAPI
- **Storage**: In-memory (no database)
- **Deployment**: Local development only (v1)

## Project Structure
```
.
├── backend/
│   ├── src/
│   │   ├── api/
│   │   │   ├── app.py          # FastAPI application entry
│   │   │   ├── cors.py         # CORS configuration
│   │   │   └── routes/
│   │   │       └── suggestions.py  # Suggestions endpoint
│   │   ├── models/
│   │   │   └── schemas.py      # Pydantic request/response models
│   │   └── services/
│   │       ├── employee_data.py    # In-memory dataset (53 employees)
│   │       ├── normalization.py    # Input normalization
│   │       └── suggestion_service.py  # Matching & ranking logic
│   ├── tests/                  # Backend tests (not implemented in v1)
│   └── requirements.txt        # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── EmployeeSuggestionCard.jsx  # Employee card
│   │   │   └── ResultsByTechnology.jsx     # Results list
│   │   ├── pages/
│   │   │   └── LandingPage.jsx  # Main application page
│   │   ├── services/
│   │   │   ├── api.js          # API client wrapper
│   │   │   └── techParser.js   # Input parsing utilities
│   │   ├── App.jsx             # Root component
│   │   ├── main.jsx            # Application entry
│   │   └── styles.css          # Global styles
│   ├── index.html              # HTML template
│   ├── package.json            # Node dependencies
│   └── vite.config.js          # Vite configuration
│
└── specs/
    └── 001-employee-suggestions/
        ├── spec.md             # Feature specification
        ├── plan.md             # Implementation plan
        ├── tasks.md            # Task breakdown
        ├── research.md         # Technical decisions
        ├── data-model.md       # Data entities
        ├── quickstart.md       # Setup instructions
        ├── contracts/
        │   └── api.md          # API contract
        └── checklists/
            └── requirements.md  # Acceptance checklist
```

## Key Features
1. **Technology Input**: Accepts comma/newline-separated technologies
2. **Smart Matching**: Case-insensitive with automatic de-duplication
3. **Deterministic Ranking**: Primary skills > secondary skills, ties broken by employee ID
4. **Exact + Similar Results**: Returns deterministic exact and similar technology matches per technology
5. **Explanation**: Shows why each employee was suggested (matched skill + type)
6. **AI Fallback**: Continues serving exact matches when OpenAI similarity is unavailable
7. **Validation**: Clear error messages for empty input
8. **Empty States**: Handles "no matches" gracefully
9. **Responsive Design**: Works on mobile, tablet, and desktop
10. **Accessible**: Keyboard navigation, semantic HTML, proper labels

## OpenAI Configuration

- Configure backend environment using backend/.env.example.
- Required variable: OPENAI_API_KEY
- Optional variable: OPENAI_MODEL (defaults to gpt-4o-mini)
- If OPENAI_API_KEY is missing/unavailable, API still responds with exact matches and sets similarityStatus to unavailable.

## Getting Started
See [quickstart.md](specs/001-employee-suggestions/quickstart.md) for setup instructions.

## API Endpoint
**POST** `/api/suggestions`

Request:
```json
{
  "technologies": ["React", "Python", "AWS"]
}
```

Response:
```json
{
  "results": [
    {
      "technology": "React",
      "similarityStatus": "not-needed",
      "suggestions": [
        {
          "employeeId": "1001",
          "name": "Alice Johnson",
          "matchType": "exact-primary",
          "matchedSkill": "React",
          "matchedVia": "react",
          "similarityReason": null
        }
      ]
    }
  ]
}
```

## Development Status
✅ Phase 1: Setup - Complete
✅ Phase 2: Foundational - Complete  
✅ Phase 3: User Story 1 (MVP) - Complete
✅ Phase 4: User Story 2 (Explanations) - Complete
✅ Phase 5: User Story 3 (Validation) - Complete
🔄 Phase 6: Polish - In Progress

## Next Steps
- Install dependencies and run locally
- Verify all acceptance criteria
- Consider deployment options for production use
