# API Contract: Secondary Skill Inclusive Suggestions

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
- Input technologies are trimmed, case-normalized, and de-duplicated.
- Empty/whitespace-only items are ignored.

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
          "employeeId": "1007",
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
- suggestions include employees matched through either primary or secondary skills.
- A single employee appears at most once per technology suggestion list.
- If an employee matches both primary and secondary for one technology, the emitted matchType is primary.
- Ordering is deterministic: primary matches first, then secondary-only matches, then existing tie-break ordering.
- Existing per-technology maximum suggestion cap remains enforced.

## Scenario Examples

### Secondary-only match example

Request:

```json
{
  "technologies": ["redux"]
}
```

Expected behavior:
- Response contains one result group for redux.
- Suggestions include employees whose secondary skills contain Redux.
- matchType is secondary for those entries unless a primary match exists.

### Mixed primary and secondary match example

Request:

```json
{
  "technologies": ["docker"]
}
```

Expected behavior:
- Primary Docker matches are ranked before secondary-only Docker matches.
- Ordering remains deterministic within each match type.
- The result list remains capped by the existing max suggestion limit.

## Error Responses

- 422 validation error when request body is missing or invalid.
- 200 with empty suggestions when no employee matches a technology in either skill category.
