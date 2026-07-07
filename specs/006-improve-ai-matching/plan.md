# Implementation Plan: Improve AI Similarity Matching

**Branch**: `006-improve-ai-matching` | **Date**: 2026-06-19 | **Spec**: [specs/006-improve-ai-matching/spec.md](spec.md)

**Input**: Feature specification from `/specs/006-improve-ai-matching/spec.md`

## Summary

Fix the AI similarity service so it returns meaningful employees for technologies completely absent from the employee skill catalog (e.g., "ember"). The root cause is a two-part bug: the AI prompt constrains the model to pick only from the existing skill catalog (making the response useless for unlisted inputs), and the post-processing filter discards any AI suggestion not already in that catalog. Both restrictions must be removed so the AI can freely reason about technology domain and the results are matched against the full employee dataset.

## Technical Context

**Language/Version**: Python 3.11+ (backend only; frontend unchanged)

**Primary Dependencies**: FastAPI, OpenAI Python SDK (already installed), existing in-memory employee dataset

**Storage**: In-memory only (no database)

**Testing**: Backend compile check, targeted smoke tests for "ember" → results, regression smoke for "react" → unchanged

**Target Platform**: Local development on Windows using uvicorn

**Project Type**: Web application backend-only bug fix

**Performance Goals**: No regression in response latency; OpenAI call remains a single bounded request per technology

**Constraints**: Keep existing API contract unchanged; do not alter frontend; preserve deterministic ordering and de-duplication

**Scale/Scope**: One-file backend fix in `openai_similarity_service.py` (prompt + filter)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)

Pre-design:
- Principle I (Minimal Stack): PASS — no new dependencies
- Principle II (Single Responsibility): PASS — no page changes
- Principle III (Simplicity): PASS — minimal single-file targeted fix
- Principle IV (Accessibility): PASS — no UI changes
- Principle V (In-Memory Only): PASS — no persistence

Result: PASS

Post-design:
- Fix is confined to `openai_similarity_service.py`; all other components unchanged
- Existing schemas, routes, frontend, and API contract are unaffected

Result: PASS

## Root Cause Analysis

### Bug 1 — AI Prompt Constrains to Catalog

In `_build_prompt()`, the current instruction says:

> "Find technologies similar to '{requested_technology}' **using this available catalog**: {available}."

When the user enters "ember", the model is told to pick from ~150 employee skills. "Ember" is not in the list, which causes the model to return an empty or confused response.

**Fix**: Change to a soft context hint:
> "Suggest up to 6 technologies that are similar to '{requested_technology}' that a software developer would know. For context, here are technologies present in the talent pool: {catalog}. Prefer these when strongly relevant, but freely suggest others if they are closely related by domain."

### Bug 2 — Post-processing Filter Discards Valid AI Suggestions

Line 99 in `get_openai_similarity_expansion()`:

```python
filtered_related = [
    tech for tech in normalized_related if tech in available_set and tech != normalized_requested
]
```

This silently removes all AI-suggested technologies not already in `available_set`, which is the skill catalog. For "ember", even if the AI correctly returns "react", this filter could discard it if there were any normalization mismatch.

**Fix**: Remove the `available_set` membership check. Keep only `!= requested_technology`. The employee matcher in `suggestion_service.py` naturally handles the case where a related technology has no employee matches.

## Project Structure

### Documentation (this feature)

```text
specs/006-improve-ai-matching/
├── plan.md              # This file
├── research.md
├── quickstart.md
└── tasks.md
```

### Source Code Changes

```text
backend/
└── src/
    └── services/
        └── openai_similarity_service.py   ← _build_prompt() + filter fix
```

**Structure Decision**: Single-file backend fix. No data model, contract, or frontend changes required.

## Phase 0: Research (COMPLETE)

Artifact: [specs/006-improve-ai-matching/research.md](research.md)

Outcomes:
- Prompt must be changed to a "soft hint" model instead of a hard "pick only from this list" constraint.
- `available_set` filter must be removed from post-processing.
- All other pipeline stages remain correct and unchanged.

## Phase 1: Design (COMPLETE)

No new data model entities required. No API contract changes. No frontend changes.

Artifact: [specs/006-improve-ai-matching/quickstart.md](quickstart.md)

## Phase 2: Implementation Plan

1. **Fix AI prompt** — `_build_prompt()` in `backend/src/services/openai_similarity_service.py`
   - Replace hard catalog-constraint instruction with a soft domain-reasoning instruction.

2. **Remove catalog filter** — `get_openai_similarity_expansion()` in same file
   - Remove `available_set` membership check; keep only `!= requested` guard.

3. **Validate**:
   - "ember" → similar-primary/secondary results from React/Angular/Vue employees
   - "react" → existing exact matches unchanged and deterministic
   - OPENAI_API_KEY unset → `similarityStatus=unavailable`, no errors

## Complexity Tracking

No constitution violations requiring justification.
