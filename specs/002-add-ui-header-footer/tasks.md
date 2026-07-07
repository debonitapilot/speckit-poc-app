# Tasks: Header Footer UI Refresh

**Input**: Design documents from /specs/002-add-ui-header-footer/

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/ui.md, quickstart.md

**Tests**: Automated test tasks are not included because the specification does not request new automated tests; validation is covered by functional, accessibility, and responsive smoke checks.

**Organization**: Tasks are grouped by user story so each story can be implemented and validated independently.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare frontend styling baseline and implementation references for the UI frame refresh.

- [x] T001 Review and annotate target frame sections in frontend/src/pages/LandingPage.jsx
- [x] T002 Define shared visual tokens and section spacing variables in frontend/src/styles.css
- [x] T003 [P] Add implementation notes for manual verification scenarios in specs/002-add-ui-header-footer/quickstart.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish common layout primitives used by all user stories.

**⚠️ CRITICAL**: No user story work starts until these are complete.

- [x] T004 Create base page-frame class structure for header/main/footer in frontend/src/styles.css
- [x] T005 Add non-breaking container and width constraints for framed layout in frontend/src/styles.css
- [x] T006 Confirm App-level wrapper compatibility for the framed layout in frontend/src/App.jsx

**Checkpoint**: Foundation ready for user story implementation.

---

## Phase 3: User Story 1 - Branded Page Frame (Priority: P1) 🎯 MVP

**Goal**: Add a realistic, trustworthy header and footer frame visible on first load.

**Independent Test**: Load the page and verify clear branded header and contextual footer are visible without any interaction.

### Implementation for User Story 1

- [x] T007 [US1] Refactor page landmarks to explicit header/main/footer structure in frontend/src/pages/LandingPage.jsx
- [x] T008 [US1] Add production-like header content (identity + purpose) in frontend/src/pages/LandingPage.jsx
- [x] T009 [US1] Add contextual footer content (supporting info + ownership text) in frontend/src/pages/LandingPage.jsx
- [x] T010 [P] [US1] Implement header visual treatment and hierarchy in frontend/src/styles.css
- [x] T011 [P] [US1] Implement footer visual treatment and separation from content in frontend/src/styles.css
- [x] T012 [US1] Tune top-level section spacing and visual balance across frame sections in frontend/src/styles.css

**Checkpoint**: User Story 1 is independently functional and demonstrable.

---

## Phase 4: User Story 2 - Core Task In Framed Layout (Priority: P2)

**Goal**: Preserve existing technology submission and result rendering behavior within the new framed page.

**Independent Test**: Submit valid technologies and verify results render as before with no overlap or obstruction by frame elements.

### Implementation for User Story 2

- [x] T013 [US2] Preserve existing submit and error handling flow while integrating frame markup in frontend/src/pages/LandingPage.jsx
- [x] T014 [US2] Prevent layout collisions between form/results and frame sections in frontend/src/styles.css
- [x] T015 [P] [US2] Adjust results-area spacing and section boundaries for framed layout in frontend/src/styles.css
- [x] T016 [US2] Verify and correct empty/error/no-match state readability within framed layout in frontend/src/styles.css

**Checkpoint**: User Stories 1 and 2 work independently and together.

---

## Phase 5: User Story 3 - Responsive Real-World Presentation (Priority: P3)

**Goal**: Ensure polished, readable frame presentation on mobile and desktop viewports.

**Independent Test**: Resize across mobile and desktop widths and verify no horizontal overflow, clear hierarchy, and readable header/footer content.

### Implementation for User Story 3

- [x] T017 [US3] Add/adjust mobile breakpoint rules for header/footer readability in frontend/src/styles.css
- [x] T018 [US3] Add/adjust desktop spacing and alignment refinements for realistic presentation in frontend/src/styles.css
- [x] T019 [US3] Verify visible keyboard focus treatment for frame and main interactive elements in frontend/src/styles.css
- [x] T020 [US3] Ensure long text and high-zoom resilience for frame sections in frontend/src/styles.css

**Checkpoint**: All user stories are independently functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final consistency, validation, and release readiness checks.

- [x] T021 [P] Update feature validation steps and expected outcomes in specs/002-add-ui-header-footer/quickstart.md
- [x] T022 Run frontend production build verification via scripts in frontend/package.json
- [x] T023 [P] Run backend regression smoke checks for existing endpoint behavior in backend/tests
- [x] T024 Document completion notes and requirement coverage in specs/002-add-ui-header-footer/plan.md

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1): no dependencies
- Foundational (Phase 2): depends on Phase 1; blocks all user stories
- User stories (Phases 3-5): depend on Phase 2 completion
- Polish (Phase 6): depends on completion of selected user stories

### User Story Dependencies

- User Story 1 (P1): starts after Foundational; no dependency on other user stories
- User Story 2 (P2): starts after Foundational; depends on US1 frame structure being present
- User Story 3 (P3): starts after Foundational; can begin after US1 baseline styles are in place

### Within Each User Story

- Structural JSX changes before style refinements
- Layout collision fixes before responsive tuning
- Accessibility and resilience checks after final style pass

### Parallel Opportunities

- T003 can run in parallel with T001-T002
- T010 and T011 can run in parallel after T007-T009
- T015 can run in parallel with T014 after T013
- T021 and T023 can run in parallel during polish

---

## Parallel Example: User Story 1

- Task: T010 [P] [US1] Implement header visual treatment and hierarchy in frontend/src/styles.css
- Task: T011 [P] [US1] Implement footer visual treatment and separation from content in frontend/src/styles.css

---

## Parallel Example: User Story 2

- Task: T014 [US2] Prevent layout collisions between form/results and frame sections in frontend/src/styles.css
- Task: T015 [P] [US2] Adjust results-area spacing and section boundaries for framed layout in frontend/src/styles.css

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2.
2. Complete Phase 3 (US1).
3. Validate first-load frame realism and clarity.
4. Demo MVP.

### Incremental Delivery

1. Deliver US1 (page frame) as MVP.
2. Deliver US2 (flow preservation in frame).
3. Deliver US3 (responsive polish and accessibility refinements).
4. Run polish validations and finalize notes.

### Parallel Team Strategy

1. One developer completes setup + foundational tasks.
2. Developer A completes US1 structure and base frame style.
3. Developer B validates and hardens US2 flow/readability.
4. Developer C performs US3 responsive and accessibility refinements.

---

## Notes

- All tasks follow the required checklist format with IDs, optional [P], and [USx] labels only in user story phases.
- File paths are explicit for direct execution by an implementation agent.
- Automated tests were intentionally omitted per specification scope; manual validation tasks are included.
