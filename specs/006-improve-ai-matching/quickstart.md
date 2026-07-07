# Quickstart: Improve AI Similarity Matching

## Goal

Fix the AI similarity service so that technologies absent from the employee skill catalog (e.g., "ember", "lit", "preact") produce meaningful similar-match results rather than empty responses.

## Prerequisites

- Python 3.11+
- Backend venv already created in `backend/.venv/`
- `OPENAI_API_KEY` set in environment or `backend/.env`

## Run Locally

```powershell
# From repo root
cd backend
.\.venv\Scripts\Activate.ps1
uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000
```

## Validate

### 1. Unknown technology with AI available

```powershell
# From backend/ with venv active and OPENAI_API_KEY set
$env:OPENAI_API_KEY="<your-key>"
.venv/Scripts/python.exe -c "
from src.services.suggestion_service import get_suggestions_for_technologies
result = get_suggestions_for_technologies(['ember'])[0].model_dump()
print('similarityStatus:', result['similarityStatus'])
print('suggestion count:', len(result['suggestions']))
for s in result['suggestions'][:3]:
    print(s['matchType'], s['matchedVia'], s['name'])
"
```

**Expected**: `similarityStatus=success`, several suggestions with `matchType=similar-primary` or `similar-secondary`, `matchedVia` showing react/angular/vue, each with a `similarityReason`.

### 2. Known technology regression (exact matches unchanged)

```powershell
.venv/Scripts/python.exe -c "
from src.services.suggestion_service import get_suggestions_for_technologies
r = get_suggestions_for_technologies(['react'])[0].model_dump()
print('similarityStatus:', r['similarityStatus'])
print('first match type:', r['suggestions'][0]['matchType'] if r['suggestions'] else 'none')
"
```

**Expected**: `similarityStatus=not-needed`, first suggestion `matchType=exact-primary`.

### 3. Fallback when AI unavailable

```powershell
# Temporarily remove key
Remove-Item Env:OPENAI_API_KEY -ErrorAction SilentlyContinue
.venv/Scripts/python.exe -c "
from src.services.suggestion_service import get_suggestions_for_technologies
r = get_suggestions_for_technologies(['ember'])[0].model_dump()
print('similarityStatus:', r['similarityStatus'])
print('suggestions:', len(r['suggestions']))
"
```

**Expected**: `similarityStatus=unavailable`, `suggestions=[]`, no errors.

### 4. Determinism check

```powershell
.venv/Scripts/python.exe -c "
from src.services.suggestion_service import get_suggestions_for_technologies
runs = [[s['employeeId'] for s in get_suggestions_for_technologies(['react'])[0].model_dump()['suggestions']] for _ in range(3)]
print(runs)
print('deterministic:', len(set(tuple(r) for r in runs)) == 1)
"
```

**Expected**: `deterministic: True`

## Execution Notes (2026-06-19)

- Backend compile check (`python -m compileall src`): PASS
- Environment check: `OPENAI_API_KEY set: False`
- Unknown technology with AI available (`ember`): BLOCKED in this environment because `OPENAI_API_KEY` is not set
- Known technology regression (`react`): PASS
    - `similarityStatus: not-needed`
    - `first match type: exact-primary`
- Fallback when AI unavailable (`ember` with no key): PASS
    - `similarityStatus: unavailable`
    - `suggestions: 0`
- Determinism check (`react`, 3 runs): PASS
    - `deterministic: True`
- Mixed request check (`['ember', 'react']`): PARTIAL
    - Observed: `[('ember', 'unavailable', 0), ('react', 'not-needed', 10)]`
    - `react` behavior is correct; `ember` success-path validation remains blocked until `OPENAI_API_KEY` is configured.

## Out of Scope

- Changes to employee dataset
- New API endpoints
- Frontend code changes
- New backend dependencies
