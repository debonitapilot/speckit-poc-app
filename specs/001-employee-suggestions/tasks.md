# Tasks: Employee Suggestions

**Input**: Design documents from `/specs/001-employee-suggestions/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/, quickstart.md

**Tests**: Not generating automated test tasks (not explicitly requested in spec). Verification is performed via acceptance checklist and manual smoke checks.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Task descriptions include exact file paths

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create web-app folder structure in backend/src/{api,models,services} and frontend/src/{components,pages,services}
- [x] T002 Initialize React app in frontend/ (creates frontend/package.json, frontend/vite.config.*, frontend/src/main.jsx, frontend/src/App.jsx)
- [x] T003 Create backend dependency list in backend/requirements.txt (FastAPI + ASGI server)
- [x] T004 [P] Add repo ignore rules in .gitignore (node_modules, dist, __pycache__, .venv)
- [x] T005 [P] Add frontend environment example in frontend/.env.example (VITE_API_BASE_URL=http://localhost:8000)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Shared plumbing required before any user story can be completed end-to-end

- [x] T006 Create FastAPI application entry in backend/src/api/app.py
- [x] T007 [P] Define request/response schemas in backend/src/models/schemas.py
- [x] T008 Implement suggestions router skeleton in backend/src/api/routes/suggestions.py (wire to app, return correct response shape)
- [x] T009 Add CORS configuration in backend/src/api/cors.py and enable it from backend/src/api/app.py for http://localhost:5173
- [x] T010 Implement API client wrapper in frontend/src/services/api.js (uses VITE_API_BASE_URL)
- [x] T011 [P] Implement technology input parsing util in frontend/src/services/techParser.js (split commas/newlines, trim, de-dupe)
- [x] T012 Create landing page skeleton in frontend/src/pages/LandingPage.jsx (form controls, submit handler placeholder, results placeholder)
- [x] T013 [P] Create results components in frontend/src/components/ResultsByTechnology.jsx and frontend/src/components/EmployeeSuggestionCard.jsx
- [x] T014 Add responsive base styling in frontend/src/styles.css and import from frontend/src/main.jsx

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Enter project needs and get suggestions (Priority: P1) 🎯 MVP

**Goal**: User enters one or more technologies and receives up to 3 ranked employee suggestions per technology.

**Independent Test**: Enter a known set of technologies and verify the UI displays grouped results with ranked employees per technology.

### Implementation for User Story 1

- [x] T015 [US1] Create in-memory employee dataset in backend/src/services/employee_data.py (>= 50 employees; enforce secondary skills max 5)
- [x] T016 [P] [US1] Implement normalization + de-duplication in backend/src/services/normalization.py (trim, case-insensitive, ignore empty)
- [x] T017 [US1] Implement matching + deterministic ranking in backend/src/services/suggestion_service.py (primary > secondary; tie by employeeId asc; top 3)
- [x] T018 [US1] Wire POST /suggestions to service in backend/src/api/routes/suggestions.py (grouped results per technology)
- [x] T019 [US1] Implement submit flow + results rendering in frontend/src/pages/LandingPage.jsx (call frontend/src/services/api.js, render grouped sections)
- [x] T020 [US1] Render grouped ranked suggestions in frontend/src/components/ResultsByTechnology.jsx (max 3 employees per technology)

**Checkpoint**: User Story 1 fully functional and independently demoable

---

## Phase 4: User Story 2 - Understand why an employee is suggested (Priority: P2)

**Goal**: Each suggested employee shows which skill matched and whether it was primary or secondary.

**Independent Test**: For each suggestion shown, verify a matched skill and match type are displayed.

### Implementation for User Story 2

- [x] T021 [US2] Populate explanation fields (matchType, matchedSkill) in backend/src/services/suggestion_service.py
- [x] T022 [US2] Display explanation in frontend/src/components/EmployeeSuggestionCard.jsx (matched skill + match type)

**Checkpoint**: User Story 2 works without changing US1 behavior

---

## Phase 5: User Story 3 - Input validation and empty states (Priority: P3)

**Goal**: Clear messages for empty input and no-match cases, without confusing or misleading output.

**Independent Test**: Submit empty input (see validation message) and submit a technology with no matches (see per-technology empty state).

### Implementation for User Story 3

- [x] T023 [US3] Add empty-input validation in frontend/src/pages/LandingPage.jsx (do not call API; show message)
- [x] T024 [US3] Ensure backend ignores empty technologies and returns one result group per normalized technology in backend/src/api/routes/suggestions.py
- [x] T025 [US3] Render "no matches" state per technology in frontend/src/components/ResultsByTechnology.jsx
- [x] T026 [US3] Add fewer-than-2-matches messaging in frontend/src/components/ResultsByTechnology.jsx

**Checkpoint**: User Story 3 works without breaking US1/US2

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Documentation + validation steps that affect multiple stories

- [x] T027 [P] Update local run instructions in specs/001-employee-suggestions/quickstart.md with concrete commands
- [x] T028 Verify and check off acceptance items in specs/001-employee-suggestions/checklists/requirements.md
- [x] T029 [P] Accessibility pass (labels, focus order, keyboard-only) in frontend/src/pages/LandingPage.jsx and frontend/src/components/*

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: Depend on Foundational completion
- **Polish (Phase 6)**: Depends on desired user stories being complete

### User Story Dependencies

- **US1 (P1)**: Depends on Phase 2 only
- **US2 (P2)**: Depends on US1 (because it adds explanation display on top of results)
- **US3 (P3)**: Depends on US1 (because it refines the input/results handling)

### Parallel Opportunities

- Phase 1: T004 and T005 can run in parallel
- Phase 2: T007, T011, T013 can run in parallel
- US1: T016 can run in parallel with T015 (once file stubs exist)
- Phase 6: T027 and T029 can run in parallel

---

## Parallel Example: User Story 1

- Task: "Implement normalization + de-duplication in backend/src/services/normalization.py"
- Task: "Create in-memory employee dataset in backend/src/services/employee_data.py"

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 (Setup)
2. Complete Phase 2 (Foundational)
3. Complete Phase 3 (US1)
4. Validate against US1 acceptance scenarios and the checklist

### Incremental Delivery

1. Deliver US1 (MVP)
2. Add US2 (explanations)
3. Add US3 (validation + empty states)
4. Finish with Polish tasks
