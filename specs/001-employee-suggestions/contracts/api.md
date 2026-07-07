# API Contract: Employee Suggestions

## Endpoint

`POST /suggestions`

## Request

### Body

```json
{
  "technologies": ["react", "python", "aws"]
}
```

### Rules

- `technologies` is required.
- Each item is trimmed and case-normalized.
- Empty/whitespace-only items are ignored.
- Duplicates are removed.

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
        }
      ]
    }
  ]
}
```

## Response Notes

- `results` includes one entry per requested (normalized) technology.
- Each entry contains `suggestions` with 0..3 employees.
- Ordering is deterministic per spec: primary matches first, then secondary; ties by ascending employee ID.

## Error Responses

- `422` validation error when the request body is missing or invalid.
- `200` with empty `suggestions` when no matches exist for a technology.
