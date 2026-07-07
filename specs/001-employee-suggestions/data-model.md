# Data Model: Employee Suggestions

## Entities

### Employee
Represents an employee available for staffing.

**Fields**
- `employeeId` (string or integer): unique identifier; used as deterministic tie-breaker.
- `name` (string)
- `primarySkills` (string[]): one or more skills
- `secondarySkills` (string[]): 0–5 skills

**Validation Rules**
- `secondarySkills.length <= 5`
- Skills are treated case-insensitively for matching.

### TechnologyRequirement
Represents a technology entered by the user.

**Fields**
- `raw` (string): as entered
- `normalized` (string): trimmed + case-normalized

**Validation Rules**
- Empty/whitespace-only technologies are ignored.
- Duplicates (by normalized value) are removed.

### Suggestion
Represents a ranked pairing between a technology requirement and an employee.

**Fields**
- `technology` (string): normalized technology token
- `employeeId`
- `name`
- `matchType` ("primary" | "secondary")
- `matchedSkill` (string)

## Relationships
- One `TechnologyRequirement` -> 0..N `Suggestion`
- One `Employee` can appear as a suggestion for multiple technologies.

## Ranking / State

For a single technology:
1. Employees with a primary-skill match rank above employees with only secondary-skill matches.
2. Ties are broken by ascending `employeeId`.
3. Return the top 3 suggestions.
