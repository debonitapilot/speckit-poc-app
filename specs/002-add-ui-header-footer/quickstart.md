# Quickstart: Header Footer UI Refresh

## Goal

Add a realistic header and footer to the existing landing page while keeping employee suggestion behavior unchanged.

## Prerequisites

- Node.js 18+
- Python 3.11+
- Existing project dependencies installed in frontend and backend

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

1. Update the landing page structure to include semantic header, main, and footer sections.
2. Add realistic header/footer copy and layout framing around existing form/results content.
3. Update styling for cohesive real-world appearance and clear section separation.
4. Keep existing parser/API call/results rendering logic unchanged.

## Validate

1. Functional regression checks:
- Enter technologies and submit.
- Confirm results still render correctly.
- Confirm loading and error states still behave as before.

2. Frame checks:
- Header is visible on first load and clearly identifies page purpose.
- Footer is visible and contextually informative.
- Header/footer do not overlap form controls or results.

3. Responsive checks:
- Verify mobile width (for example 360px) has no horizontal scrolling.
- Verify desktop width has balanced spacing and hierarchy.

4. Accessibility checks:
- Tab through interactive controls from top to bottom.
- Confirm focus states are visible.
- Confirm labels and landmarks remain meaningful.

## Execution Notes (2026-06-03)

- Frontend build verification passed via `npm run build` in `frontend/`.
- Backend pytest execution was attempted but unavailable in the current environment (`No module named pytest`).
- Backend regression smoke check completed via `python -m compileall src` in `backend/`.

## Out of Scope

- Backend API changes
- Employee ranking logic changes
- New routes/pages beyond the existing landing page
