# Implementation Plan: Employee Suggestions

**Branch**: `[001-employee-suggestions]` | **Date**: 2026-06-03 | **Spec**: [specs/001-employee-suggestions/spec.md](spec.md)

**Input**: Feature specification from `/specs/001-employee-suggestions/spec.md`

## Summary

Build a responsive React landing page that accepts one or more required technologies and returns up to 3 ranked employee suggestions per technology. Implement the matching/ranking logic and the in-memory employee dataset in a FastAPI backend with a typed API contract. Ranking is deterministic: primary-skill matches outrank secondary-skill matches; ties are broken by ascending employee ID.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11+ (backend), Node.js 18+ (frontend tooling)

**Primary Dependencies**: FastAPI (backend), React (frontend)

**Storage**: In-memory only (no database, no persistence)

**Testing**: pytest (backend). Frontend verification via acceptance checklist + basic manual smoke tests (v1)

**Target Platform**: Local development on Windows (v1)

**Project Type**: Web application (frontend + backend)

**Performance Goals**: Return suggestions within 5 seconds for an in-memory dataset of at least 50 employees

**Constraints**: No DB; deterministic ranking; keyboard-usable UI; responsive layout

**Scale/Scope**: Single landing page + results; one API endpoint; mock in-memory dataset

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)

Gates:
- React frontend + FastAPI backend explicitly allowed (constitution v1.1.0).
- No database and no persistence (in-memory only).
- Accessibility baseline: semantic HTML, labels, keyboard navigation.
- Keep dependency surface minimal.

Result: PASS (constitution amended for this architecture).

## Project Structure

### Documentation (this feature)

```text
specs/001-employee-suggestions/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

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
└── tests/
```

**Structure Decision**: Use a two-folder web app layout (`frontend/` + `backend/`) to keep the React UI and FastAPI API cleanly separated.

## Phase 0: Research (COMPLETE)

Artifacts:
- [specs/001-employee-suggestions/research.md](research.md)

Outcomes:
- Selected FastAPI for typed schemas and a straightforward contract.
- Selected React for the responsive UI.
- Confirmed no DB/persistence; deterministic ranking.

## Phase 1: Design (COMPLETE)

Artifacts:
- [specs/001-employee-suggestions/data-model.md](data-model.md)
- [specs/001-employee-suggestions/contracts/api.md](contracts/api.md)
- [specs/001-employee-suggestions/quickstart.md](quickstart.md)

Design Notes:
- API: `POST /suggestions` accepts a list of technologies and returns grouped suggestions.
- Ranking: primary > secondary; tie by employee ID asc; top 3.

## Phase 2: Implementation Plan

1) Backend skeleton
- Create FastAPI app entrypoint and router for `/suggestions`.
- Add Pydantic request/response models.
- Add in-memory employee dataset module.

2) Matching + ranking service
- Normalize inputs (trim, case-insensitive, de-dupe).
- For each technology, compute matches and explanations.
- Sort deterministically and return top 3.

3) Backend tests
- Unit tests for normalization, ranking, ties, and top-3 truncation.
- API-level tests for empty input and no-matches behavior.

4) Frontend skeleton
- Create React app with a single landing page.
- Add form (textarea/input) that supports comma/newline inputs.
- Call backend API and render grouped result sections.

5) UX + accessibility + responsiveness
- Validation and empty states.
- Keyboard-only navigation works end-to-end.
- Responsive layout for narrow screens.

6) Acceptance verification
- Use [specs/001-employee-suggestions/checklists/requirements.md](checklists/requirements.md) to verify each requirement.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
