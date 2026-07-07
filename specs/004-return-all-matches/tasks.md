# Tasks: Return All Matches

**Input**: Design documents from `/specs/004-return-all-matches/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No explicit TDD/test-first request in the specification; this task list uses implementation + validation tasks.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Every task includes an exact file path

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare feature workspace artifacts and implementation baseline

- [x] T001 Capture feature-004 implementation notes and execution checklist in specs/004-return-all-matches/quickstart.md
- [x] T002 Verify active feature pointer and planning context in .github/copilot-instructions.md
- [x] T003 [P] Reconfirm feature requirements coverage list for implementation in specs/004-return-all-matches/spec.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core backend prerequisites that must be ready before user-story implementation

**CRITICAL**: No user story work starts until these are complete

- [x] T004 Audit truncation and ordering touchpoints in backend/src/services/suggestion_service.py
- [x] T005 [P] Confirm response model fields remain compatible with full result sets in backend/src/models/schemas.py
- [x] T006 [P] Confirm API route behavior remains schema-compatible for unchanged endpoint contract in backend/src/api/routes/suggestions.py
- [x] T007 Define deterministic ranking/de-duplication invariants for implementation and validation in specs/004-return-all-matches/data-model.md

**Checkpoint**: Foundation ready - user stories can begin

---

## Phase 3: User Story 1 - Return Complete Match Set (Priority: P1) 🎯 MVP

**Goal**: Return all matching employees for each requested technology instead of limiting to three

**Independent Test**: Submit technologies with more than three known matches and verify every matched employee is returned in that technology group

### Implementation for User Story 1

- [x] T008 [US1] Remove fixed per-technology top-3 truncation from matching pipeline in backend/src/services/suggestion_service.py
- [x] T009 [US1] Ensure full candidate lists are emitted by technology without dropping valid matches in backend/src/services/suggestion_service.py
- [x] T010 [US1] Keep technology-group output shape unchanged while returning full arrays in backend/src/services/suggestion_service.py
- [x] T011 [US1] Validate end-to-end API response includes all matches for >3 scenarios using commands documented in specs/004-return-all-matches/quickstart.md

**Checkpoint**: US1 is independently functional and demonstrably returns full match sets

---

## Phase 4: User Story 2 - Preserve Deterministic Ranking (Priority: P2)

**Goal**: Maintain stable, deterministic ordering with primary-first precedence in expanded result sets

**Independent Test**: Repeat identical queries and verify identical ordering with primary before secondary-only matches

### Implementation for User Story 2

- [x] T012 [US2] Preserve and verify primary-over-secondary ranking logic for all returned matches in backend/src/services/suggestion_service.py
- [x] T013 [US2] Preserve deterministic tie-break behavior for same-priority matches in backend/src/services/suggestion_service.py
- [x] T014 [US2] Preserve employee de-duplication within each technology group when both skill types match in backend/src/services/suggestion_service.py
- [x] T015 [US2] Run repeat-query ordering validation steps and record outcomes in specs/004-return-all-matches/quickstart.md

**Checkpoint**: US2 ordering behavior is stable, deterministic, and independently validated

---

## Phase 5: User Story 3 - Keep Existing UX Behavior (Priority: P3)

**Goal**: Keep existing grouped response and UI flow intact while rendering larger suggestion sets

**Independent Test**: Execute normal submission flows and verify grouped rendering, explanation fields, and no-match behavior remain unchanged

### Implementation for User Story 3

- [x] T016 [US3] Verify API contract examples and response notes still match implemented behavior in specs/004-return-all-matches/contracts/api.md
- [x] T017 [P] [US3] Confirm frontend grouped rendering handles larger suggestion arrays without structural changes in frontend/src/components/ResultsByTechnology.jsx
- [x] T018 [P] [US3] Confirm no frontend API client contract changes are required for full result sets in frontend/src/services/api.js
- [x] T019 [US3] Perform regression run for grouped submission and no-match scenarios using steps in specs/004-return-all-matches/quickstart.md

**Checkpoint**: US3 UX compatibility is preserved with expanded backend results

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final consistency, docs, and readiness checks across all stories

- [x] T020 [P] Align implementation notes and manual validation commands with final behavior in specs/004-return-all-matches/quickstart.md
- [x] T021 [P] Update acceptance traceability from FRs/SCs to completed implementation tasks in specs/004-return-all-matches/tasks.md
- [x] T022 Execute final backend and frontend smoke checks and capture outcomes in IMPLEMENTATION_COMPLETE.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies
- **Phase 2 (Foundational)**: Depends on Phase 1 - blocks all user stories
- **Phase 3 (US1)**: Depends on Phase 2 completion
- **Phase 4 (US2)**: Depends on Phase 2; can begin after US1 core truncation removal is in place
- **Phase 5 (US3)**: Depends on Phase 2; validates compatibility after US1/US2 behavior updates
- **Phase 6 (Polish)**: Depends on all user stories being complete

### User Story Dependencies

- **US1 (P1)**: Starts after Foundational, no dependency on other user stories
- **US2 (P2)**: Starts after Foundational, validates ranking behavior over US1 full-result output
- **US3 (P3)**: Starts after Foundational, validates API/UI compatibility with US1/US2 outcomes

### Within Each User Story

- Implement core service behavior first
- Preserve ranking/de-duplication invariants second
- Run story-specific independent validation last

---

## Parallel Opportunities

- **Setup**: T003 can run in parallel with T001/T002
- **Foundational**: T005 and T006 can run in parallel after T004 starts
- **US3**: T017 and T018 can run in parallel
- **Polish**: T020 and T021 can run in parallel before T022

---

## Parallel Example: User Story 1

```bash
# US1 has mostly sequential service work in one file; run validation preparation in parallel only after service edits stabilize.
Task: "Validate end-to-end API response includes all matches for >3 scenarios using commands documented in specs/004-return-all-matches/quickstart.md"
```

## Parallel Example: User Story 2

```bash
# Ranking and tie-break checks can be prepared together once service updates are complete.
Task: "Preserve deterministic tie-break behavior for same-priority matches in backend/src/services/suggestion_service.py"
Task: "Run repeat-query ordering validation steps and record outcomes in specs/004-return-all-matches/quickstart.md"
```

## Parallel Example: User Story 3

```bash
# Frontend compatibility checks can be executed together.
Task: "Confirm frontend grouped rendering handles larger suggestion arrays without structural changes in frontend/src/components/ResultsByTechnology.jsx"
Task: "Confirm no frontend API client contract changes are required for full result sets in frontend/src/services/api.js"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2
2. Complete Phase 3 (US1)
3. Validate full-match return behavior with >3-match scenarios
4. Demo/deploy MVP behavior change

### Incremental Delivery

1. Foundation complete
2. Deliver US1 (complete results)
3. Deliver US2 (deterministic ranking safeguards)
4. Deliver US3 (UX/API compatibility regression)
5. Final polish and smoke checks

### Parallel Team Strategy

1. One developer completes Foundational service audit (T004/T007)
2. Second developer can prepare API/frontend compatibility checks (T006, T017, T018)
3. Merge on service updates, then run shared validation and polish

---

## Notes

- [P] tasks are isolated by file or concern and safe to parallelize
- User-story labels provide traceability to spec acceptance scenarios
- Every story has explicit independent test criteria
- Keep changes focused on truncation removal and behavior preservation

## Acceptance Traceability

- FR-001, FR-002, FR-003: Covered by T008, T009, T011
- FR-004: Covered by T014
- FR-005, FR-006, FR-007: Covered by T012, T013, T015
- FR-008, FR-009, FR-010: Covered by T010, T016, T019
- SC-001: Validated by T011 execution results in specs/004-return-all-matches/quickstart.md
- SC-002: Validated by T015 repeat-query determinism step in specs/004-return-all-matches/quickstart.md
- SC-003: Validated by T019 grouped/no-match regression checks in specs/004-return-all-matches/quickstart.md
- SC-004: Requires reviewer feedback collection in project review process