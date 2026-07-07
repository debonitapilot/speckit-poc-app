# Implementation Plan: Match Secondary Skills

**Branch**: `[003-match-secondary-skills]` | **Date**: 2026-06-05 | **Spec**: [specs/003-match-secondary-skills/spec.md](spec.md)

**Input**: Feature specification from `/specs/003-match-secondary-skills/spec.md`

## Summary

Extend employee suggestion matching so requested technologies are evaluated against both primary and secondary skills while preserving the current API shape, deterministic ordering, and frontend user flow. Implementation remains in the existing FastAPI suggestion service with no stack or architecture changes.

## Technical Context

**Language/Version**: Python 3.11+ backend, JavaScript (React 18) frontend unchanged

**Primary Dependencies**: FastAPI backend service layer, existing in-memory employee dataset, React 18 + Vite frontend (consuming existing endpoint)

**Storage**: In-memory only (no database)

**Testing**: pytest backend tests (where available), targeted API behavior checks, frontend regression smoke checks

**Target Platform**: Local development on Windows via uvicorn backend and Vite frontend

**Project Type**: Web application (backend logic enhancement with unchanged UI contract)

**Performance Goals**: Maintain current response behavior with no noticeable latency regression for current in-memory dataset size

**Constraints**: Preserve POST /suggestions contract, deterministic ranking, per-technology suggestion cap, and no-match behavior

**Scale/Scope**: Single matching-flow enhancement in backend services and related tests/documentation

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)

Pre-design gate review:
- Minimal stack remains unchanged (React + FastAPI), satisfying principle I.
- Scope is focused to one feature behavior change in matching logic, satisfying principle II and III.
- No UI accessibility regressions are introduced because response schema/flow stays consistent with current frontend consumption, satisfying principle IV.
- Data remains in-memory with no persistence additions, satisfying principle V.

Result: PASS

Post-design gate review:
- Research and contract artifacts preserve endpoint compatibility and deterministic behavior.
- Data model and quickstart keep implementation within existing service boundaries.
- No new frameworks or persistence mechanisms are introduced.

Result: PASS

## Project Structure

### Documentation (this feature)

```text
specs/003-match-secondary-skills/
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

**Structure Decision**: Keep existing frontend/backend layout and implement the feature in backend matching services while preserving frontend contract compatibility.

## Phase 0: Research (COMPLETE)

Artifacts:
- [specs/003-match-secondary-skills/research.md](research.md)

Outcomes:
- Confirmed no stack changes are needed.
- Defined deterministic ranking strategy with primary-first priority.
- Defined per-technology de-duplication behavior before truncation.
- Confirmed API schema can remain unchanged.

## Phase 1: Design (COMPLETE)

Artifacts:
- [specs/003-match-secondary-skills/data-model.md](data-model.md)
- [specs/003-match-secondary-skills/contracts/api.md](contracts/api.md)
- [specs/003-match-secondary-skills/quickstart.md](quickstart.md)

Design Notes:
- Match evaluation expands to both primary and secondary skill sets.
- Employee appears once per technology with primary taking precedence when both match.
- Ordering remains deterministic and capped per existing configuration.

## Phase 2: Implementation Plan

1) Extend matching evaluation
- Update service logic to check normalized requested technologies against both primary and secondary skill collections.
- Record match metadata compatible with existing response fields.

2) Enforce de-duplication and ranking
- De-duplicate per employee per technology before result truncation.
- Apply ranking buckets: primary matches first, secondary-only next, then existing deterministic tie-break.

3) Preserve contracts and behavior
- Keep request/response schema unchanged.
- Preserve existing normalization, validation, no-match handling, and max suggestions policy.

4) Add and run validation coverage
- Add/adjust backend tests for secondary-only matches, mixed matches, de-duplication, and ordering.
- Run regression checks for existing primary-match behavior.

5) Verify end-to-end behavior
- Confirm frontend renders new secondary-inclusive results without UI code changes.
- Confirm no regressions in loading/error/no-result states.

## Complexity Tracking

No constitution violations requiring justification.

## Execution Status

Implemented on 2026-06-05:
- Refactored `backend/src/services/suggestion_service.py` to use explicit ranking priority constants and max suggestion constants.
- Implemented explicit candidate assembly across both primary and secondary skills with per-technology employee de-duplication.
- Preserved deterministic ranking order (primary first, then secondary, ties by employeeId) and existing per-technology cap.
- Kept API contract and frontend consumption unchanged.
- Updated feature artifacts (`contracts/api.md`, `research.md`, `quickstart.md`) with executable validation guidance and behavior notes.
