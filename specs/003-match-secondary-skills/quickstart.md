# Quickstart: Match Secondary Skills

## Goal

Enhance employee suggestion results so requested technologies match against both primary and secondary employee skills while preserving existing API schema and UX flow.

## Prerequisites

- Node.js 18+
- Python 3.11+
- Backend dependencies installed from backend/requirements.txt
- Frontend dependencies installed from frontend/package.json

## Run Locally

### 1) Start backend

From repository root:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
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

1. Update backend suggestion matching logic to evaluate both primary and secondary skills.
2. Ensure one employee appears once per technology group even when both skill types match.
3. Preserve deterministic ranking with primary matches prioritized over secondary-only matches.
4. Keep response schema and frontend rendering contract unchanged.
5. Keep existing per-technology suggestion cap unchanged.

## Validate

1. API behavior checks:
- Submit technology known only in secondary skills and verify matching employees are returned.
- Submit technology with both primary and secondary matches and verify primary-first ordering.
- Verify no duplicate employee rows per technology.
- Verify response shape remains unchanged.

Example API calls from backend/ terminal:

```powershell
python -c "from src.services.suggestion_service import find_matching_employees; print([s.model_dump() for s in find_matching_employees('redux')])"
python -c "from src.services.suggestion_service import find_matching_employees; print([s.model_dump() for s in find_matching_employees('docker')])"
python -c "from src.services.suggestion_service import get_suggestions_for_technologies; print([r.model_dump() for r in get_suggestions_for_technologies(['React', 'react', 'Docker'])])"
```

2. Regression checks:
- Existing primary-only matching scenarios still pass.
- No-match behavior remains unchanged.
- Existing max suggestion count per technology remains enforced.

3. Frontend checks:
- Existing grouped results render without UI changes.
- Match type labels and matched skill explanation still display correctly.

## Out of Scope

- Database introduction or persistence changes
- New API endpoint creation
- New UI page flows

## Execution Notes (2026-06-05)

- Matching service refactored to use explicit constants for match priority and max suggestions.
- Candidate assembly now explicitly evaluates both primary and secondary skills per employee.
- De-duplication is enforced per employee per technology before sorting and truncation.
- Planned validation commands were executed in backend and confirmed expected secondary-inclusive behavior.
- Frontend production build passed using npm run build in frontend/.
