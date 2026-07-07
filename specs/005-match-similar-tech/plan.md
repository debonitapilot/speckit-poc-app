# Implementation Plan: Match Similar Technologies with OpenAI Expansion

**Branch**: `[005-match-similar-tech]` | **Date**: 2026-06-19 | **Spec**: [specs/005-match-similar-tech/spec.md](spec.md)

**Input**: Feature specification from `/specs/005-match-similar-tech/spec.md`

## Summary

Enhance the current employee suggestion flow to keep exact matching behavior and add OpenAI-powered similar-technology expansion so users still receive relevant candidates when exact skill matches are unavailable or limited, with deterministic JSON output and graceful fallback behavior.

## Technical Context

**Language/Version**: Python 3.11+ backend, JavaScript (React 18) frontend

**Primary Dependencies**: FastAPI, Pydantic models, existing in-memory employee dataset, frontend fetch service, OpenAI API integration for similarity expansion

**Storage**: In-memory only (no database)

**Testing**: pytest backend tests where available, targeted backend contract checks, frontend smoke/build validation

**Target Platform**: Local development on Windows using uvicorn + Vite

**Project Type**: Web application (backend service enhancement + frontend rendering adjustments)

**Performance Goals**: Maintain responsive local interactions for current in-memory dataset while adding similarity enrichment with bounded per-request AI expansion

**Constraints**: Keep existing architecture and endpoint; deterministic ordering; one employee per technology group; no persistence changes; OpenAI outages must not break exact matching

**Scale/Scope**: Single feature slice across backend matching pipeline, API schemas/contract, and frontend result rendering metadata

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)

Pre-design gate review:
- Principle I (Web App, Minimal Stack): PASS. Keep existing React + FastAPI structure and add only one external AI integration.
- Principle II (Single Responsibility Pages): PASS. Existing pages remain single-purpose; only suggestion content logic changes.
- Principle III (Simplicity): PASS. OpenAI is introduced only for similarity inference; no new infrastructure layer.
- Principle IV (Accessibility): PASS. No interaction model change required; existing semantic rendering remains.
- Principle V (In-Memory Only): PASS. Employee data remains in-memory and non-persistent.

Result: PASS

Post-design gate review:
- Research confirms bounded integration and strict JSON normalization for AI output.
- Data model and contract preserve existing endpoint and deterministic behavior.
- Quickstart keeps local, minimal setup and no persistence additions.

Result: PASS

## Project Structure

### Documentation (this feature)

```text
specs/005-match-similar-tech/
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
│   │   └── routes/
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

**Structure Decision**: Maintain the existing frontend/backend split. Implement similarity expansion in backend services and extend response rendering on existing frontend components without introducing new app surfaces.

## Phase 0: Research (COMPLETE)

Artifact:
- [specs/005-match-similar-tech/research.md](research.md)

Outcomes:
- OpenAI selected as similarity provider per user input.
- AI output will be normalized to strict internal JSON before merging with employee matches.
- Graceful degradation behavior selected for OpenAI unavailability.
- No database or architecture expansion required.

## Phase 1: Design (COMPLETE)

Artifacts:
- [specs/005-match-similar-tech/data-model.md](data-model.md)
- [specs/005-match-similar-tech/contracts/api.md](contracts/api.md)
- [specs/005-match-similar-tech/quickstart.md](quickstart.md)

Design Notes:
- Added explicit similarity expansion entity and per-technology similarity status.
- Added deterministic match-type priority across exact and similar paths.
- Contract retains `POST /suggestions` while extending payload semantics for explainability.
- Quickstart includes OpenAI key setup and fallback validation path.

## Phase 2: Implementation Plan

1. Add OpenAI similarity service
- Create a backend service to request related technologies for each normalized input technology.
- Enforce strict parsing/validation of AI output and normalize related technologies.

2. Integrate similarity into suggestion pipeline
- Keep existing exact matching flow.
- Invoke similarity expansion when exact coverage is missing or insufficient per feature rule.
- Compute additional candidates from related technologies and merge with exact candidates.

3. Extend schemas and API response semantics
- Update backend schemas to represent expanded match types and similarity metadata.
- Ensure one employee per technology group with deterministic ranking and clear rationale fields.

4. Update frontend rendering for enriched suggestions
- Render new match-type labels and similarity explanations.
- Preserve existing grouped-by-technology display and no-match messaging.

5. Validate behavior and resilience
- Verify exact-only, similar-only, mixed, and no-match paths.
- Verify deterministic ordering across repeated requests.
- Verify fallback behavior when OpenAI is unavailable.

## Complexity Tracking

No constitution violations requiring justification.
