# Feature Specification: Employee Suggestions

**Feature Branch**: `[001-employee-suggestions]`

**Created**: 2026-06-02

**Status**: Draft

**Input**: User description: "I want to build a website which will give me suggestions of employee for a project. There will be a landing page where user will give the demands of a project, It can consist of several different technologies as input. There will be a in memory mock employee table with the colums like employee ID, Name,primary skills, Secondary skills(5 skills max). Now when a user will give input of technologies needed for a project it will search and give suggestions of 2 or 3 employees order by most likely to less likely for each of the technologies. The UI should be clean and user friendly."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Enter project needs and get suggestions (Priority: P1)

A user opens the landing page, enters the technologies needed for a project, and receives employee suggestions ranked from most likely to least likely match for each requested technology.

**Why this priority**: This is the primary value of the website: quickly identifying candidate employees based on required technologies.

**Independent Test**: Can be tested by entering a known set of technologies and verifying the app returns 2–3 ranked employee suggestions per technology based on the mock employee data.

**Acceptance Scenarios**:

1. **Given** the user is on the landing page, **When** they enter one technology and submit, **Then** the system shows 2–3 suggested employees for that technology in ranked order.
2. **Given** the user is on the landing page, **When** they enter multiple technologies and submit, **Then** the system shows a separate ranked list of 2–3 employees for each technology.

---

### User Story 2 - Understand why an employee is suggested (Priority: P2)

A user can see which skills caused each employee to be suggested so they can trust the results.

**Why this priority**: Explanations reduce confusion and make the results actionable.

**Independent Test**: Can be tested by verifying each suggested employee displays the matched skill(s) that correspond to the requested technology.

**Acceptance Scenarios**:

1. **Given** results are displayed, **When** the user views a suggested employee, **Then** the system displays the matched skill (primary or secondary) that drove the suggestion.

---

### User Story 3 - Input validation and empty states (Priority: P3)

A user receives clear feedback when they submit empty or invalid input, or when no employees match.

**Why this priority**: Prevents user confusion and improves usability.

**Independent Test**: Can be tested by submitting empty input and by submitting a technology that does not exist in the mock data.

**Acceptance Scenarios**:

1. **Given** the input field is empty, **When** the user submits, **Then** the system shows a clear message explaining that at least one technology is required.
2. **Given** the user submits a technology with no matching employees, **When** results are displayed, **Then** the system shows a clear “no matches” message for that technology.

---

### Edge Cases

- What happens when the user enters the same technology multiple times (e.g., duplicates, mixed casing)?
- What happens when the user enters more technologies than the UI can comfortably display?
- How does the system handle leading/trailing whitespace and comma-separated inputs?
- What happens when multiple employees tie for the same rank?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a landing page where users can enter one or more technologies needed for a project.
- **FR-002**: System MUST accept multiple technologies in a single submission (e.g., comma-separated, newline-separated, or mixed).
- **FR-003**: System MUST contain an in-memory mock employee dataset with at least the following fields: employee ID, name, primary skills, and secondary skills (up to 5).
- **FR-004**: For each requested technology, the system MUST return up to 3 suggested employees ranked from most likely match to least likely match.
- **FR-005**: The system MUST display results grouped by requested technology.
- **FR-006**: The system MUST explain why an employee was suggested (at minimum, which skill matched the requested technology).
- **FR-007**: The system MUST treat technology matching as case-insensitive.
- **FR-008**: The system MUST handle empty input by showing a user-friendly validation message and must not display misleading results.
- **FR-009**: When there are fewer than 2 matching employees for a requested technology, the system MUST display all available matches and indicate that fewer matches were found.
- **FR-010**: The UI MUST be clean, readable, and usable with keyboard-only navigation.
- **FR-011**: The system MUST de-duplicate technologies within a single submission after trimming whitespace and normalizing case.
- **FR-012**: The system MUST rank employees for a requested technology using a deterministic rule: primary-skill match ranks higher than secondary-skill match; ties are broken by employee ID in ascending order.
- **FR-013**: If more than 3 employees match a technology, the system MUST show only the top 3 based on the ranking rule.

### Key Entities *(include if feature involves data)*

- **Employee**: Represents an employee available for staffing; attributes include employee ID, name, primary skills (one or more), and secondary skills (0–5).
- **Technology Requirement**: Represents a technology entered by the user as part of a project’s needs.
- **Suggestion**: Represents a ranked pairing of a technology requirement to an employee, with an explanation of the match.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can enter technologies and see results within 5 seconds for a mock dataset of at least 50 employees.
- **SC-002**: For a set of 10 representative test inputs, the system returns 2–3 ranked suggestions per technology (or fewer when insufficient matches exist) with a visible explanation for each suggestion.
- **SC-003**: At least 90% of users (internal testers) can complete the primary task (enter technologies and interpret results) on the first attempt without assistance.
- **SC-004**: All interactive UI elements are reachable and operable using only the keyboard.

## Assumptions

- The dataset is mock/in-memory and does not require user authentication.
- Technology input is free-form text; common separators (commas, new lines) are supported.
- Ranking follows the deterministic rule defined in the requirements.
- The website is intended for local development and uses a local backend service for suggestions.
