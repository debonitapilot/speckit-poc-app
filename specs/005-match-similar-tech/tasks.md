# Tasks: Match Similar Technologies with OpenAI Expansion

**Input**: Design documents from /specs/005-match-similar-tech/

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test tasks are not included because the specification does not explicitly request TDD or new automated test creation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: [ID] [P?] [Story] Description

- [P]: Can run in parallel (different files, no dependencies)
- [Story]: Which user story this task belongs to (US1, US2, US3)
- Every task includes an exact file path

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare runtime dependencies and feature documentation scaffolding.

- [X] T001 Add OpenAI SDK dependency in backend/requirements.txt
- [X] T002 Create OpenAI environment variable usage notes in backend/.env.example
- [X] T003 Align feature quickstart prerequisites for OpenAI key in specs/005-match-similar-tech/quickstart.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core backend contract and shared matching primitives that all user stories depend on.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T004 Define similarity-aware enums and response fields in backend/src/models/schemas.py
- [X] T005 [P] Add shared match priority constants for exact/similar ranking in backend/src/services/suggestion_service.py
- [X] T006 [P] Add technology list normalization helper for AI-derived technologies in backend/src/services/normalization.py
- [X] T007 Add per-technology similarity status propagation in backend/src/api/routes/suggestions.py

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Find Similar-Skill Employees When Exact Skill Is Missing (Priority: P1) 🎯 MVP

**Goal**: Return relevant employees through AI-derived similar technologies when exact matches are not available.

**Independent Test**: Submit angular where no direct exact match exists, verify related-tech employees (for example react) are returned with non-empty suggestions.

### Implementation for User Story 1

- [X] T008 [P] [US1] Implement OpenAI similarity client with strict JSON parsing in backend/src/services/openai_similarity_service.py
- [X] T009 [US1] Add similarity expansion orchestration for zero/insufficient exact coverage in backend/src/services/suggestion_service.py
- [X] T010 [US1] Merge exact and similar candidate pools with employee de-duplication in backend/src/services/suggestion_service.py
- [X] T011 [US1] Add graceful fallback path for OpenAI unavailability status in backend/src/services/suggestion_service.py
- [X] T012 [US1] Include similarityStatus in grouped response assembly in backend/src/api/routes/suggestions.py
- [X] T013 [US1] Update MVP scenario guidance for no-exact-to-similar flow in specs/005-match-similar-tech/quickstart.md

**Checkpoint**: User Story 1 is independently functional and demoable.

---

## Phase 4: User Story 2 - Include Both Exact and Similar Suggestions Clearly (Priority: P2)

**Goal**: Clearly distinguish exact and similar suggestions with human-readable rationale.

**Independent Test**: Submit a technology producing mixed exact and similar results, verify each suggestion contains explicit match type and rationale for similar matches.

### Implementation for User Story 2

- [X] T014 [US2] Extend suggestion schema fields (matchedVia, similarityReason) in backend/src/models/schemas.py
- [X] T015 [US2] Populate matchedVia and similarityReason for similar candidates in backend/src/services/suggestion_service.py
- [X] T016 [US2] Update API contract examples for mixed exact/similar output in specs/005-match-similar-tech/contracts/api.md
- [X] T017 [P] [US2] Render new match-type labels for exact-primary/exact-secondary/similar-primary/similar-secondary in frontend/src/components/EmployeeSuggestionCard.jsx
- [X] T018 [P] [US2] Display similarity rationale and matched-via details in frontend/src/components/EmployeeSuggestionCard.jsx
- [X] T019 [US2] Show per-technology similarity status messaging in frontend/src/components/ResultsByTechnology.jsx

**Checkpoint**: User Stories 1 and 2 are independently functional.

---

## Phase 5: User Story 3 - Receive Structured JSON Responses for UI Consumption (Priority: P3)

**Goal**: Preserve a stable, deterministic JSON contract for exact-only, similar-only, mixed, and no-match paths.

**Independent Test**: Execute exact-only, similar-only, mixed, and no-match requests and confirm stable field presence/order and deterministic ranking across repeated calls.

### Implementation for User Story 3

- [X] T020 [US3] Refactor grouped response builder to always emit consistent field set in backend/src/services/suggestion_service.py
- [X] T021 [US3] Enforce deterministic ordering with four-tier priority then employeeId in backend/src/services/suggestion_service.py
- [X] T022 [US3] Keep frontend API consumption schema-compatible for new response fields in frontend/src/services/api.js
- [X] T023 [US3] Update response consistency and fallback examples in specs/005-match-similar-tech/contracts/api.md
- [X] T024 [US3] Document repeat-query determinism and contract checks in specs/005-match-similar-tech/quickstart.md

**Checkpoint**: All user stories are independently functional with stable response contract.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final hardening and developer guidance updates spanning all user stories.

- [X] T025 [P] Add OpenAI configuration and fallback notes in README.md
- [X] T026 [P] Update backend service module exports for new similarity client in backend/src/services/__init__.py
- [X] T027 Run end-to-end manual validation commands and capture final execution notes in specs/005-match-similar-tech/quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1): No dependencies - can start immediately.
- Foundational (Phase 2): Depends on Setup completion - blocks all user stories.
- User Stories (Phase 3+): Depend on Foundational completion.
- Polish (Phase 6): Depends on all targeted user stories being complete.

### User Story Dependencies

- US1 (P1): Starts after Foundational and delivers MVP.
- US2 (P2): Depends on US1 similarity pipeline to enrich display metadata.
- US3 (P3): Depends on US1/US2 data semantics to lock stable contract behavior.

### Dependency Graph

- US1 -> US2 -> US3

---

## Parallel Opportunities

- Setup: T002 and T003 can run in parallel after T001.
- Foundational: T005 and T006 can run in parallel after T004.
- US2: T017 and T018 can run in parallel after T015.
- Polish: T025 and T026 can run in parallel.

## Parallel Example: User Story 1

```bash
Task: T008 Implement OpenAI similarity client in backend/src/services/openai_similarity_service.py
Task: T013 Update MVP scenario guidance in specs/005-match-similar-tech/quickstart.md
```

## Parallel Example: User Story 2

```bash
Task: T017 Render extended match-type labels in frontend/src/components/EmployeeSuggestionCard.jsx
Task: T018 Display similarity rationale details in frontend/src/components/EmployeeSuggestionCard.jsx
```

## Parallel Example: User Story 3

```bash
Task: T022 Keep frontend API consumption schema-compatible in frontend/src/services/api.js
Task: T024 Document determinism and contract checks in specs/005-match-similar-tech/quickstart.md
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational.
3. Complete Phase 3: User Story 1.
4. Validate US1 independently using angular-like no-exact scenarios.
5. Demo/deploy MVP behavior.

### Incremental Delivery

1. Deliver US1 for core AI fallback value.
2. Deliver US2 for explainability and mixed-result clarity.
3. Deliver US3 for stable contract behavior and deterministic repeatability.
4. Complete Polish for configuration/docs and validation notes.

### Parallel Team Strategy

1. One developer implements backend similarity expansion (US1/US3 backend tasks).
2. One developer implements frontend rendering updates (US2 UI tasks).
3. One developer keeps docs/contracts/quickstart aligned.

---

## Notes

- [P] tasks are safe parallel units with different files and no incomplete dependencies.
- Each user story section is independently testable by its stated independent test.
- Prefer small commits per task or coherent task bundle.
