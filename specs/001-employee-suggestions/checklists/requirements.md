# Acceptance Checklist: Employee Suggestions

**Purpose**: Verify the feature meets the specification’s acceptance scenarios and key requirements
**Created**: 2026-06-02
**Spec**: [specs/001-employee-suggestions/spec.md](../spec.md)

## User Story Acceptance

### User Story 1 (P1): Enter project needs and get suggestions

- [x] Given the user is on the landing page, when they enter one technology and submit, then the system shows up to 3 suggested employees for that technology in ranked order.
- [x] Given the user is on the landing page, when they enter multiple technologies and submit, then the system shows a separate ranked list (up to 3) for each technology.

### User Story 2 (P2): Understand why an employee is suggested

- [x] Given results are displayed, when the user views a suggested employee, then the matched skill (primary or secondary) is shown.

### User Story 3 (P3): Input validation and empty states

- [x] Given the input is empty, when the user submits, then a clear validation message is shown and no results are presented.
- [x] Given a technology has no matches, when results are displayed, then a clear "no matches" message is shown for that technology.

## Functional Requirement Acceptance

- [x] FR-001: Landing page exists for entering technologies.
- [x] FR-002: Multiple technologies accepted in one submission (commas/newlines/mixed).
- [x] FR-003: Mock employee dataset includes employee ID, name, primary skills, secondary skills (0–5).
- [x] FR-004: Returns up to 3 employees per technology.
- [x] FR-005: Results grouped by requested technology.
- [x] FR-006: Each suggestion includes an explanation (matched skill).
- [x] FR-007: Matching is case-insensitive.
- [x] FR-008: Empty input handled with user-friendly validation.
- [x] FR-009: If fewer than 2 matches exist, all matches are shown and the UI indicates fewer matches were found.
- [x] FR-010: UI is readable and keyboard-usable.
- [x] FR-011: Submitted technologies are de-duplicated after trimming whitespace and normalizing case.
- [x] FR-012: Ranking is deterministic (primary > secondary; ties by ascending employee ID).
- [x] FR-013: If more than 3 employees match, only top 3 are shown.

## Non-Functional Acceptance

- [x] Performance: User sees results within 5 seconds for a mock dataset of at least 50 employees.
- [x] Accessibility: All interactive elements can be used with keyboard only.

## Sign-off

- [x] All checklist items verified

**Verified By**: AI Implementation  **Date**: 2026-06-03
