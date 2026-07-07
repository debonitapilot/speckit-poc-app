# Data Model: Return All Matches

## Entities

### Employee Skill Profile
Represents one employee in the in-memory talent dataset.

Fields:
- employeeId (string): unique stable identifier
- name (string): display name
- primarySkills (array[string]): primary skill list
- secondarySkills (array[string]): secondary skill list

Validation Rules:
- employeeId is unique across records.
- Skill matching is case-insensitive after normalization.
- Duplicate skill values in one list are treated as one logical match.

### Technology Query
Represents one normalized technology requested by the user.

Fields:
- technology (string): normalized value used for matching
- sourceIndex (integer, optional): original ordering marker

Validation Rules:
- Empty values are discarded before matching.
- Duplicate technologies are de-duplicated at input normalization.

### Employee Match Candidate
Represents one employee matched to one technology before final output.

Fields:
- technology (string)
- employeeId (string)
- name (string)
- matchType (enum): primary | secondary
- matchedSkill (string)

Validation Rules:
- One employee appears at most once per technology group.
- If primary and secondary both match, effective matchType is primary.

### Technology Match Group
Represents final output list for one requested technology.

Fields:
- technology (string)
- suggestions (array[Employee Match Candidate])

Validation Rules:
- suggestions are deterministically ordered.
- suggestions include all matched employees (no fixed top-N truncation).

## Relationships

- One Technology Query maps to exactly one Technology Match Group.
- One Employee Skill Profile may appear in many Technology Match Groups.
- Each Technology Match Group contains zero or more de-duplicated Employee Match Candidates.

## State Transitions

1. Normalize and de-duplicate requested technologies.
2. Evaluate each employee for primary/secondary matches per technology.
3. De-duplicate candidate rows by employee per technology.
4. Apply deterministic ordering: primary first, then secondary-only, then tie-break by employeeId.
5. Return full ordered candidate list for each technology without truncation.
