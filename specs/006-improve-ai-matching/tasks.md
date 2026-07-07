# Tasks: Improve AI Similarity Matching

**Input**: Design documents from `/specs/006-improve-ai-matching/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, quickstart.md

**Tests**: No explicit TDD request in the specification. Validation tasks are included using smoke checks documented in quickstart.md.

**Organization**: Tasks are grouped by user story to enable independent implementation and validation of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)
- Every task includes an exact file path

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Confirm implementation baseline and documentation scaffolding are complete.

- [x] T001 Verify `backend/src/services/openai_similarity_service.py` compiles cleanly after plan-phase fix via `python -m compileall src`
- [x] T002 [P] Confirm `backend/.env.example` documents `OPENAI_API_KEY` and `OPENAI_MODEL` for local setup
- [x] T003 [P] Confirm `specs/006-improve-ai-matching/quickstart.md` contains all validation commands

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Ensure the two bug-fix changes are correctly present in `openai_similarity_service.py` before user-story validation begins.

**⚠️ CRITICAL**: No user story validation can begin until this phase is complete.

- [x] T004 Verify `_build_prompt()` in `backend/src/services/openai_similarity_service.py` uses soft domain-reasoning instruction (not hard catalog constraint)
- [x] T005 [P] Verify `get_openai_similarity_expansion()` in `backend/src/services/openai_similarity_service.py` no longer filters by `available_set` (only `!= normalized_requested` guard remains)
- [x] T006 [P] Run full backend compile check via `python -m compileall src` from `backend/` to confirm no syntax errors in any service file

**Checkpoint**: Foundational fix is verified — user story smoke validation can begin.

---

## Phase 3: User Story 1 - Receive Results for Unlisted Technologies via AI Domain Reasoning (Priority: P1) 🎯 MVP

**Goal**: Entering a technology absent from the employee skill catalog (e.g., "ember") returns employees with similar domain skills rather than an empty response.

**Independent Test**: Run `get_suggestions_for_technologies(['ember'])` with `OPENAI_API_KEY` set and verify `similarityStatus=success` and at least one suggestion with `matchType=similar-primary` or `similar-secondary`.

### Implementation for User Story 1

- [ ] T007 [US1] Run US1 smoke test (ember → AI-derived similar results) using command in `specs/006-improve-ai-matching/quickstart.md` with `OPENAI_API_KEY` configured (blocked: OPENAI_API_KEY not set)
- [ ] T008 [US1] Verify each returned suggestion for "ember" contains non-null `matchedVia` (e.g., "react", "angular") and non-null `similarityReason` in `backend/src/services/suggestion_service.py` output (blocked: requires T007 success path)
- [ ] T009 [US1] Verify `similarityStatus=success` is set in the `TechnologyResult` for "ember" in `backend/src/services/suggestion_service.py` (blocked: requires T007 success path)

**Checkpoint**: User Story 1 is independently functional and demoable — unknown technologies now return relevant candidates.

---

## Phase 4: User Story 2 - AI Expands Beyond Catalog-Only Constraint (Priority: P2)

**Goal**: The AI suggests technologies based on domain knowledge, not just the existing employee skill catalog, so related technologies like "react" and "angular" are returned for "ember" even though "ember" is absent.

**Independent Test**: Inspect `_build_prompt()` output for "ember" and confirm the instruction uses free domain reasoning. Confirm "react", "angular", or "vue" appear in AI response's `relatedTechnologies` and are not filtered out in `filtered_related`.

### Implementation for User Story 2

- [x] T010 [US2] Verify `_build_prompt()` in `backend/src/services/openai_similarity_service.py` sends free-domain reasoning instruction to OpenAI (check function body matches plan fix)
- [x] T011 [P] [US2] Verify `filtered_related` in `get_openai_similarity_expansion()` contains only `!= normalized_requested` guard — no `available_set` restriction — in `backend/src/services/openai_similarity_service.py`
- [ ] T012 [US2] Run multi-tech test including an unknown technology alongside a known one (e.g., `['ember', 'react']`) and verify "react" returns `similarityStatus=not-needed` while "ember" returns `similarityStatus=success` in `backend/src/services/suggestion_service.py` output (partial: verified react=not-needed; blocked for ember=success because OPENAI_API_KEY not set)

**Checkpoint**: User Story 2 is independently verifiable — AI output is no longer restricted to catalog technologies.

---

## Phase 5: User Story 3 - Clear Transparency When AI Is Used or Unavailable (Priority: P3)

**Goal**: Each similar-match result includes a readable explanation, and removing the API key produces a clean `unavailable` status rather than errors or misleading results.

**Independent Test**: Run "ember" with `OPENAI_API_KEY` unset and verify `similarityStatus=unavailable`, `suggestions=[]`, and no exceptions raised.

### Implementation for User Story 3

- [x] T013 [US3] Run fallback smoke test (unset `OPENAI_API_KEY`, submit "ember") using command in `specs/006-improve-ai-matching/quickstart.md` and verify `similarityStatus=unavailable` with empty suggestions and no error
- [ ] T014 [P] [US3] Verify each similar-match suggestion in a live "ember" response contains a non-empty `similarityReason` string by inspecting `backend/src/services/suggestion_service.py` candidate assembly output (blocked: requires OPENAI_API_KEY for live similar results)
- [x] T015 [US3] Verify frontend renders `similarityReason` and `matchedVia` for similar-match cards by checking `frontend/src/components/EmployeeSuggestionCard.jsx` renders these fields (no code change expected — existing rendering already covers these fields)

**Checkpoint**: All user stories are independently functional with full transparency on AI usage.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Regression check, determinism validation, and documentation finalization.

- [x] T016 [P] Run determinism check for "react" (repeat 3 times, verify identical ordered employeeId lists) using command in `specs/006-improve-ai-matching/quickstart.md`
- [x] T017 [P] Run regression check for "react" exact matches (verify `similarityStatus=not-needed`, first match is `exact-primary`) to confirm no behavioral regression from the fix
- [x] T018 Update `specs/006-improve-ai-matching/quickstart.md` with actual execution notes (pass/fail status, sample output) for each validation step

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - start immediately
- **Foundational (Phase 2)**: Depends on Phase 1 - blocks all user story validation
- **User Stories (Phases 3-5)**: Depend on Phase 2 completion
- **Polish (Phase 6)**: Depends on all user stories passing

### User Story Dependencies

- **US1 (P1)**: Starts after Foundational — core smoke validation
- **US2 (P2)**: Starts after Foundational — code inspection + multi-tech test
- **US3 (P3)**: Starts after Foundational — fallback smoke + rendering check

### Within Each User Story

- Code inspection tasks before live smoke runs
- Smoke runs before result annotation

---

## Parallel Opportunities

- T002 and T003 can run in parallel with T001
- T005 and T006 can run in parallel after T004
- T011 can run in parallel with T010
- T014 can run in parallel with T013
- T016 and T017 can run in parallel

---

## Parallel Example: User Story 2

```bash
Task: T010 - Verify _build_prompt() free-domain instruction in openai_similarity_service.py
Task: T011 [P] - Verify filtered_related has only != normalized_requested guard
```

## Parallel Example: Polish

```bash
Task: T016 [P] - Determinism check for "react"
Task: T017 [P] - Regression check for "react" exact matches
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2 (verify fix is present)
2. Complete Phase 3 (US1 smoke: ember → results)
3. Validate and demo: unknown technology now returns similar-domain employees

### Incremental Delivery

1. US1: Core unlisted-technology flow working
2. US2: Confirm AI expansion is unconstrained from catalog
3. US3: Confirm fallback and transparency fields working
4. Polish: Regression and determinism confirmed

---

## Notes

- All [P] tasks operate on different files or concerns and are safe to parallelize
- The code fix was applied during the `/speckit.plan` phase; Phase 1-2 tasks verify it is correctly in place
- No new files need to be created — this is entirely a validation + documentation task list on top of an already-applied fix
- Avoid: running live OpenAI smoke tests before confirming compile (T001/T006) passes
