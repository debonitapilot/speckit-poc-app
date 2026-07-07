# Implementation Plan: Return All Matches

**Branch**: `[004-return-all-matches]` | **Date**: 2026-06-05 | **Spec**: [specs/004-return-all-matches/spec.md](spec.md)

**Input**: Feature specification from `/specs/004-return-all-matches/spec.md`

## Summary

Remove the current per-technology top-3 result cap so every employee matching requested technologies by primary or secondary skills is returned, while preserving deterministic ranking, grouped response structure, and existing frontend behavior.

## Technical Context

**Language/Version**: Python 3.11+ backend, JavaScript (React 18) frontend unchanged

**Primary Dependencies**: FastAPI backend services and schemas, existing in-memory employee dataset, React 18 + Vite frontend

**Storage**: In-memory only (no database)

**Testing**: pytest backend tests where available, targeted backend behavior checks, frontend smoke validation

**Target Platform**: Local development on Windows using uvicorn and Vite

**Project Type**: Web application (backend matching rule update, frontend contract unchanged)

**Performance Goals**: Maintain responsive local API behavior while returning full match sets for current in-memory dataset size

**Constraints**: Remove top-3 truncation only; preserve deterministic order, grouped response shape, de-duplication, and no-match behavior

**Scale/Scope**: Single feature change in suggestion service output sizing and related documentation updates

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)

Pre-design gate review:
- Existing React + FastAPI stack remains unchanged and minimal, aligned with principles I and III.
- Scope is limited to suggestion output behavior, aligned with principle II.
- No accessibility contract changes are introduced in this planning phase, aligned with principle IV.
- No persistence layer changes are introduced, aligned with principle V.

Result: PASS

Post-design gate review:
- Research and contracts preserve endpoint shape and existing UX compatibility.
- Data model maintains in-memory and deterministic behavior constraints.
- No new framework, infrastructure, or persistence dependencies introduced.

Result: PASS

## Project Structure

### Documentation (this feature)

```text
specs/004-return-all-matches/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── api.md
└── tasks.md
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── api/
│   ├── models/
│   └── services/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── index.html
```

**Structure Decision**: Keep the existing split frontend/backend architecture and implement behavior changes in backend suggestion services while preserving frontend contract compatibility.

## Phase 0: Research (COMPLETE)

Artifacts:
- [specs/004-return-all-matches/research.md](research.md)

Outcomes:
- Remove fixed top-3 truncation as primary behavior change.
- Keep API endpoint and request/response schema unchanged.
- Preserve deterministic ranking and de-duplication rules for complete result sets.

## Phase 1: Design (COMPLETE)

Artifacts:
- [specs/004-return-all-matches/data-model.md](data-model.md)
- [specs/004-return-all-matches/contracts/api.md](contracts/api.md)
- [specs/004-return-all-matches/quickstart.md](quickstart.md)

Design Notes:
- Full candidate lists are returned per technology with no fixed truncation.
- Primary-over-secondary precedence and stable tie-break logic remain unchanged.
- Grouped output and no-match semantics remain unchanged for frontend compatibility.

## Phase 2: Implementation Plan

1) Remove fixed result cap
- Update backend matching service to stop truncating to three suggestions per technology.

2) Preserve ranking and uniqueness
- Keep deterministic sorting logic and per-technology employee de-duplication.
- Preserve primary precedence when both primary and secondary match for one employee.

3) Preserve API/UI compatibility
- Keep endpoint path, request schema, response shape, and explanation fields unchanged.
- Confirm frontend grouped rendering works with larger result arrays.

4) Validate behavior
- Run targeted backend checks for technologies with >3 matches.
- Validate no-match behavior and input normalization/de-duplication remain unchanged.
- Run frontend build/smoke checks.

## Complexity Tracking

No constitution violations requiring justification.
