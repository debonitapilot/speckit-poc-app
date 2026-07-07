# Tasks: Match Secondary Skills

**Input**: Design documents from `/specs/003-match-secondary-skills/`

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/api.md, quickstart.md

**Tests**: No new automated test-writing tasks are included because the feature specification did not explicitly request a TDD workflow. Validation tasks are included via quickstart and acceptance checks.

**Organization**: Tasks are grouped by user story to enable independent implementation and validation.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare feature-specific implementation and validation artifacts.

- [x] T001 Align validation commands and expected outcomes in specs/003-match-secondary-skills/quickstart.md
- [x] T002 Confirm API contract examples for mixed primary/secondary matches in specs/003-match-secondary-skills/contracts/api.md
- [x] T003 [P] Capture ranking and de-duplication decisions for implementers in specs/003-match-secondary-skills/research.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core backend matching structure that all user stories depend on.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [x] T004 Refactor candidate assembly flow entry points in backend/src/services/suggestion_service.py
- [x] T005 Define explicit match-priority and limit constants used by ranking in backend/src/services/suggestion_service.py

**Checkpoint**: Foundation ready - user story work can begin.

---

## Phase 3: User Story 1 - Include Secondary Skill Matches (Priority: P1) 🎯 MVP

**Goal**: Return employees matched through both primary and secondary skills in technology suggestions.

**Independent Test**: Submit technologies that match only secondary skills and verify matching employees appear in response groups.

### Implementation for User Story 1

- [x] T006 [US1] Implement secondary-skill candidate collection for each technology in backend/src/services/suggestion_service.py
- [x] T007 [US1] De-duplicate employee candidates per technology before truncation in backend/src/services/suggestion_service.py
- [x] T008 [US1] Preserve matchedSkill and matchType population for secondary matches in backend/src/services/suggestion_service.py
- [x] T009 [P] [US1] Verify request normalization + de-duplication still feed grouped matching correctly in backend/src/api/routes/suggestions.py
- [x] T010 [P] [US1] Validate contract alignment for secondary-only scenarios in specs/003-match-secondary-skills/contracts/api.md

**Checkpoint**: User Story 1 should be functional and independently verifiable.

---

## Phase 4: User Story 2 - Preserve Ranking Quality (Priority: P2)

**Goal**: Keep ordering deterministic with primary matches ranked ahead of secondary-only matches.

**Independent Test**: Submit mixed-match technologies and verify primary-first ordering with stable tie-break behavior.

### Implementation for User Story 2

- [x] T011 [US2] Apply deterministic sort key (priority then employeeId) across combined candidates in backend/src/services/suggestion_service.py
- [x] T012 [US2] Enforce primary-over-secondary precedence when an employee matches in both categories in backend/src/services/suggestion_service.py
- [x] T013 [US2] Enforce existing max suggestions cap after ranking and de-duplication in backend/src/services/suggestion_service.py
- [x] T014 [P] [US2] Document ranking expectations and verification examples in specs/003-match-secondary-skills/quickstart.md

**Checkpoint**: User Story 2 should be independently verifiable with deterministic ranking.

---

## Phase 5: User Story 3 - Keep Existing UX Intact (Priority: P3)

**Goal**: Keep the current API response shape and frontend presentation behavior unchanged while backend matching improves.

**Independent Test**: Run existing submission flows and confirm grouped display, no-match messages, and explanation fields remain intact.

### Implementation for User Story 3

- [x] T015 [US3] Confirm response model compatibility for secondary-inclusive output in backend/src/models/schemas.py
- [x] T016 [US3] Verify grouped rendering and no-match behavior remain unchanged with updated responses in frontend/src/components/ResultsByTechnology.jsx
- [x] T017 [P] [US3] Verify API client handling remains unchanged for response schema in frontend/src/services/api.js

**Checkpoint**: User Story 3 should be independently verifiable without UI regressions.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final consistency checks and delivery documentation.

- [x] T018 [P] Update implementation notes and runbook expectations in specs/003-match-secondary-skills/plan.md
- [x] T019 Run full feature validation checklist and capture outcomes in specs/003-match-secondary-skills/quickstart.md
- [x] T020 [P] Record completion status and scope notes in IMPLEMENTATION_COMPLETE.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1.
- **User Stories (Phase 3+)**: Depend on Phase 2 completion.
- **Polish (Phase 6)**: Depends on completion of target user stories.

### User Story Dependencies

- **US1 (P1)**: Starts after Foundational completion.
- **US2 (P2)**: Starts after US1 baseline candidate assembly is complete in backend/src/services/suggestion_service.py.
- **US3 (P3)**: Starts after US1/US2 backend behavior is stable enough for frontend regression checks.

### Dependency Graph

- Setup → Foundational → US1 → US2 → US3 → Polish

---

## Parallel Opportunities

- **Setup**: T003 can run in parallel with T001 and T002.
- **US1**: T009 and T010 can run in parallel after T006-T008 are complete.
- **US2**: T014 can run in parallel with T011-T013 once ranking behavior is implemented.
- **US3**: T017 can run in parallel with T015-T016.
- **Polish**: T018 and T020 can run in parallel; T019 runs after implementation is complete.

---

## Parallel Example: User Story 1

```bash
Task: "T009 [US1] Verify request normalization + de-duplication still feed grouped matching correctly in backend/src/api/routes/suggestions.py"
Task: "T010 [US1] Validate contract alignment for secondary-only scenarios in specs/003-match-secondary-skills/contracts/api.md"
```

## Parallel Example: User Story 2

```bash
Task: "T014 [US2] Document ranking expectations and verification examples in specs/003-match-secondary-skills/quickstart.md"
Task: "T011-T013 [US2] Implement deterministic ranking and cap enforcement in backend/src/services/suggestion_service.py"
```

## Parallel Example: User Story 3

```bash
Task: "T017 [US3] Verify API client handling remains unchanged for response schema in frontend/src/services/api.js"
Task: "T015-T016 [US3] Validate model and grouped rendering compatibility"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2.
2. Complete Phase 3 (US1).
3. Validate secondary-only matching behavior end-to-end.
4. Demo/deploy MVP if acceptable.

### Incremental Delivery

1. Deliver US1 (secondary-inclusive matching).
2. Deliver US2 (deterministic ranking hardening).
3. Deliver US3 (frontend/API compatibility verification).
4. Finish polish tasks and release notes.

### Team Strategy

1. One developer focuses on backend service tasks in backend/src/services/suggestion_service.py.
2. A second developer can run contract/quickstart/front-end verification tasks once backend changes stabilize.
3. Re-converge for final validation and documentation updates.
