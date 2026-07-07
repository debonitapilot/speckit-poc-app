# Data Model: AI-Assisted Similar Technology Matching

## Entities

### Technology Request
Represents one normalized user-provided technology term.

Fields:
- technology (string): normalized requested technology value
- sourceIndex (integer, optional): original request position for stable grouping

Validation Rules:
- Empty or whitespace-only values are removed before processing.
- Duplicate normalized technologies are de-duplicated.

### Similarity Expansion
Represents AI-derived related technologies for one requested technology.

Fields:
- requestedTechnology (string)
- relatedTechnologies (array[string])
- provider (enum): openai
- status (enum): success | unavailable | invalid-response
- rationaleByTechnology (object<string, string>): explanation per related technology

Validation Rules:
- requestedTechnology must be present.
- relatedTechnologies must be normalized and de-duplicated.
- relatedTechnologies must not include empty values.

### Employee Capability Profile
Represents one employee in in-memory talent dataset.

Fields:
- employeeId (string): unique stable identifier
- name (string)
- primarySkills (array[string])
- secondarySkills (array[string])

Validation Rules:
- employeeId is unique.
- Skill comparison is case-insensitive after normalization.

### Suggestion Candidate
Represents one employee recommendation for one requested technology.

Fields:
- technology (string): original requested technology
- employeeId (string)
- name (string)
- matchType (enum): exact-primary | exact-secondary | similar-primary | similar-secondary
- matchedSkill (string): concrete employee skill that matched
- matchedVia (string): exact or similar technology used for match
- similarityReason (string, optional): populated for similar matches

Validation Rules:
- One employee appears at most once per requested technology in final output.
- If an employee qualifies via multiple paths, highest priority matchType is kept.
- similarityReason is required for similar-* match types.

### Technology Result Group
Represents final response unit for one requested technology.

Fields:
- technology (string)
- suggestions (array[Suggestion Candidate])
- similarityStatus (enum): success | unavailable | not-needed

Validation Rules:
- Suggestions are deterministically ordered by match priority then employeeId.
- Group exists even when suggestions is empty.

## Relationships

- One Technology Request maps to one Technology Result Group.
- One Technology Request may map to zero or one Similarity Expansion.
- One Similarity Expansion may produce many related technologies.
- One Employee Capability Profile can appear in many Technology Result Groups.

## State Transitions

1. Normalize and de-duplicate requested technologies.
2. Compute exact employee matches per requested technology.
3. If exact coverage is insufficient per feature policy, request OpenAI-based related technologies.
4. Validate and normalize related technologies from AI response.
5. Compute additional employee matches using related technologies.
6. Merge exact and similar candidates, de-duplicate per employee, keep highest-priority match.
7. Sort deterministically and return grouped JSON response including similarity status.
