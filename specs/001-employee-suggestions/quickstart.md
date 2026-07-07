# Quickstart: Employee Suggestions

## Prerequisites

- Node.js 18+ (for the React dev server)
- Python 3.11+ (for FastAPI)

## Run (Local Dev)

### 1) Backend (FastAPI)

From repo root:

```powershell
# Navigate to backend
cd backend

# Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Start the API server
uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/`

### 2) Frontend (React)

From repo root (in a new terminal):

```powershell
# Navigate to frontend
cd frontend

# Copy environment example
copy .env.example .env

# Install dependencies
npm install

# Start the dev server
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Verify

1. Open `http://localhost:5173` in your browser
2. Enter technologies separated by commas or new lines (e.g., "React, Python, AWS")
3. Click "Find Employees"
4. Confirm results are grouped per technology
5. Confirm each suggestion shows:
   - Employee name and ID
   - Rank (#1, #2, #3)
   - Match type badge (Primary Skill / Secondary Skill)
   - Matched skill name
6. Test keyboard-only navigation:
   - Tab through form fields and button
   - Press Enter to submit
   - All interactive elements should be reachable

## Test Cases

Try these inputs:

- **Single technology**: `React`
- **Multiple technologies**: `React, Python, AWS`
- **Mixed separators**: `React, Python
  AWS, Docker`
- **Duplicates**: `react, React, REACT` (should de-duplicate)
- **Empty input**: (blank) - should show validation error
- **Unknown technology**: `UnknownTech123` - should show "no matches"
