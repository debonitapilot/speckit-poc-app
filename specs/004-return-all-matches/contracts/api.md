# API Contract: Full Match Suggestions

## Endpoint

POST /suggestions

## Request

### Body

```json
{
  "technologies": ["react", "python", "aws"]
}
```

### Rules

- technologies is required.
- Input values are trimmed, case-normalized, and de-duplicated.
- Empty values are ignored.

## Response (200)

```json
{
  "results": [
    {
      "technology": "react",
      "suggestions": [
        {
          "employeeId": "1001",
          "name": "A. Employee",
          "matchType": "primary",
          "matchedSkill": "React"
        },
        {
          "employeeId": "1023",
          "name": "B. Employee",
          "matchType": "secondary",
          "matchedSkill": "React"
        }
      ]
    }
  ]
}
```

## Response Notes

- One results entry is returned per normalized requested technology.
- suggestions include all employees matching via primary or secondary skills.
- A single employee appears at most once per technology group.
- If an employee matches both skill categories for one technology, matchType is primary.
- Ordering is deterministic: primary matches first, then secondary-only, then existing tie-break ordering.
- No fixed top-3 cap is applied in this feature.

## Scenario Examples

### Technology with many matches

Request:

```json
{
  "technologies": ["python"]
}
```

Expected behavior:
- All employees matching python in either primary or secondary skills are returned.
- Result order remains deterministic and primary-first.

### Technology with no matches

Request:

```json
{
  "technologies": ["unknown-tech"]
}
```

Expected behavior:
- Response contains a result group for unknown-tech.
- suggestions is an empty array.

## Error Responses

- 422 validation error when request body is missing or invalid.
- 200 with empty suggestions for technologies that have no matches.
