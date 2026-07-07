# Research: Employee Suggestions (React + FastAPI)

## Decisions

### Decision: React frontend + FastAPI backend
**Rationale**: Separates UI from matching logic, enables typed API contract, and keeps the in-memory dataset centralized for consistent ranking behavior.
**Alternatives considered**:
- Static-only (vanilla JS + local matching): simpler, but you chose a Python backend.
- Flask: workable, but fewer typed-contract affordances.
- Django: heavier than needed for an in-memory, no-DB service.

### Decision: In-memory storage only (no DB)
**Rationale**: Meets requirement of no database and keeps implementation minimal.
**Alternatives considered**:
- SQLite/Postgres: rejected (explicitly out of scope).

### Decision: Deterministic ranking rules
**Rationale**: Ensures results are testable and stable. Primary-skill matches rank higher than secondary; ties by ascending employee ID.
**Alternatives considered**:
- Fuzzy matching / synonyms: useful but adds ambiguity and more complexity; defer unless explicitly required.

### Decision: Local development only for v1
**Rationale**: Minimizes deployment complexity while building the core feature.
**Alternatives considered**:
- Cloud deployment: can be added later once core UX/logic is validated.
