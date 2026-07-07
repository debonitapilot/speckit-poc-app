# Data Model: Match Secondary Skills

## Entities

### Employee Skill Profile
Represents an employee record used by the suggestion engine.

Fields:
- employeeId (string): stable unique employee identifier
- name (string): display name
- primarySkills (array[string]): canonical list of primary skills
- secondarySkills (array[string]): canonical list of secondary skills

Validation Rules:
- employeeId must be unique across records.
- Skill comparisons must be case-insensitive after normalization.
- primarySkills and secondarySkills may overlap, but duplicate skill labels in a single list should be treated as one logical skill.

### Technology Query
Represents one normalized requested technology term.

Fields:
- technology (string): normalized query term
- sourceIndex (integer, optional): original input ordering marker

Validation Rules:
- technology must be non-empty after trim/normalization.
- duplicate requested technologies are merged into one logical query unit.

### Employee Match Candidate
Represents a candidate match for one technology before final truncation.

Fields:
- technology (string): normalized requested technology
- employeeId (string): employee identifier
- name (string): employee display name
- matchType (enum): primary | secondary
- matchedSkill (string): original skill label that matched the technology

Validation Rules:
- One employee may appear at most once per technology in final output.
- If both primary and secondary match for same employee/technology, effective matchType resolves to primary.

### Technology Match Result
Represents final API response group for a single technology.

Fields:
- technology (string): normalized requested technology
- suggestions (array[Employee Match Candidate]): sorted and capped list

Validation Rules:
- suggestions must be deterministically ordered.
- suggestions length must honor the existing maximum-per-technology cap.

## Relationships

- One Employee Skill Profile can produce zero or more Employee Match Candidates for each Technology Query.
- One Technology Query maps to exactly one Technology Match Result group.
- Technology Match Result contains zero to N de-duplicated Employee Match Candidates.

## State Transitions

1. Input technologies are normalized and de-duplicated.
2. For each technology, all employees are evaluated against primary and secondary skills.
3. Candidate list is de-duplicated by employee per technology.
4. Ranking applies deterministic priority: primary matches first, then secondary-only matches, then existing tie-break rule.
5. Final list is truncated to the configured maximum and emitted in response.
