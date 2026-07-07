# Quickstart: AI-Assisted Similar Technology Suggestions

## Goal

Return employees for requested technologies using exact matching first and OpenAI-assisted similar-technology expansion when exact coverage is unavailable or insufficient.

## Prerequisites

- Node.js 18+
- Python 3.11+
- Backend dependencies installed from backend/requirements.txt
- Frontend dependencies installed from frontend/package.json
- OpenAI API key available as environment variable OPENAI_API_KEY

## Run Locally

### 1) Start backend

From repository root:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
$env:OPENAI_API_KEY="<your-key>"
$env:OPENAI_MODEL="gpt-4o-mini"
uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000
```

### 2) Start frontend

In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

## Implement

1. Add backend similarity-expansion service that calls OpenAI API and returns strict JSON (requested technology, related technologies, rationales).
2. Integrate similarity expansion into suggestion pipeline after exact-match evaluation.
3. Merge exact and similar candidate sets with deterministic ranking and per-technology de-duplication.
4. Extend response schema and frontend rendering to show new match types and similarity reasons.
5. Add fallback behavior when OpenAI is unavailable.

## Validate

1. Exact-only scenario:
- Submit technology with known exact matches and verify exact matches appear first with deterministic ordering.

2. Similarity scenario:
- Submit technology with no exact matches but known related technologies in employee data and verify similar matches are returned.
- Verify each similar suggestion includes matchedVia and similarityReason.

3. Fallback scenario:
- Temporarily unset OPENAI_API_KEY and verify similarityStatus=unavailable while exact matching continues.

4. Contract stability:
- Validate consistent response structure for exact-only, similar-only, mixed, and no-match paths.

5. Repeat-query determinism:
- Run the same request at least three times and verify ordered employee IDs remain identical.

Example API checks from backend terminal:

```powershell
python -c "from src.services.suggestion_service import get_suggestions_for_technologies; print([r.model_dump() for r in get_suggestions_for_technologies(['angular'])])"
python -c "from src.services.suggestion_service import get_suggestions_for_technologies; print([r.model_dump() for r in get_suggestions_for_technologies(['react'])])"
python -c "from src.services.suggestion_service import get_suggestions_for_technologies; print([[s['employeeId'] for s in r['suggestions']] for r in [x.model_dump() for x in get_suggestions_for_technologies(['react'])]])"
```

## Execution Notes (to be updated after validation run)

- Backend compile check: `python -m compileall src` passed on 2026-06-19.
- Frontend build check: `npm run build` passed on 2026-06-19.
- Similarity fallback check (OPENAI_API_KEY unset): `elm` request returned `similarityStatus=unavailable` with empty suggestions.
- Determinism check (repeated same input): three consecutive `react` runs returned identical ordered employeeId lists.

## Out of Scope

- New database or persistent storage
- Frontend workflow redesign beyond rendering enriched suggestion metadata
- New endpoint creation outside existing /suggestions route
