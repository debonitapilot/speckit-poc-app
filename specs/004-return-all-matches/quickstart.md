# Quickstart: Return All Matches

## Goal

Return every employee that matches requested technologies through primary or secondary skills, while preserving deterministic ordering and existing grouped response behavior.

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

1. Remove fixed top-3 truncation in backend matching service.
2. Preserve employee de-duplication per technology.
3. Preserve deterministic ranking and primary-over-secondary precedence.
4. Preserve request/response contract and grouped result shape.

## Validate

1. API behavior checks:
- Submit technology with more than three expected matches and verify all are returned.
- Verify no duplicate employee rows per technology.
- Verify primary matches precede secondary-only matches.
- Verify response shape is unchanged.

Example API checks from backend terminal:

```powershell
python -c "from src.services.suggestion_service import find_matching_employees; print(len(find_matching_employees('python')))"
python -c "from src.services.suggestion_service import find_matching_employees; print([s.model_dump() for s in find_matching_employees('react')])"
python -c "from src.services.suggestion_service import get_suggestions_for_technologies; print([r.model_dump() for r in get_suggestions_for_technologies(['python','docker'])])"
```

2. Regression checks:
- No-match behavior remains unchanged.
- Input normalization/de-duplication remains unchanged.
- Frontend grouped rendering still works with larger suggestion arrays.

## Execution Results (2026-06-05)

- Backend syntax check: `python -m compileall src` passed.
- Full result count check: `find_matching_employees('python')` returned 25 matches (not truncated).
- Grouped regression check: `react` returned 10 matches and `unknown-tech` returned 0 matches.
- Ordering check snapshot: first five `react` matches were all `primary`, preserving match-priority ordering.
- Frontend compatibility check: `npm run build` completed successfully.

## Repeat-Query Determinism Check

Run this command multiple times and verify the same ordered employee IDs are printed each time:

```powershell
python -c "from src.services.suggestion_service import find_matching_employees; print([s.employeeId for s in find_matching_employees('python')])"
```

## Out of Scope

- Pagination or virtual scrolling redesign
- New endpoint creation
- Persistence model changes
