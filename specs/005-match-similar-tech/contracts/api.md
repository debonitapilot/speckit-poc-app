# API Contract: AI-Assisted Similar Technology Suggestions

## Endpoint

POST /suggestions

## Request

### Body

```json
{
  "technologies": ["angular", "python"]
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
      "technology": "angular",
      "similarityStatus": "success",
      "suggestions": [
        {
          "employeeId": "1007",
          "name": "B. Employee",
          "matchType": "similar-primary",
          "matchedSkill": "React",
          "matchedVia": "react",
          "similarityReason": "React and Angular are both component-based frontend frameworks."
        }
      ]
    }
  ]
}
```

## Response Notes

- One result group is returned per normalized requested technology.
- Suggestions can include exact and similar matches.
- A single employee appears at most once per requested technology group.
- Deterministic ordering is required by priority then employeeId.
- Each suggestion includes a stable field set: employeeId, name, matchType, matchedSkill, matchedVia, similarityReason.
- For exact-* match types, similarityReason is null and matchedVia equals the requested technology.
- similarityStatus indicates similarity-expansion behavior per requested technology:
  - success: AI-based related technologies were used.
  - unavailable: similarity could not be computed; only exact matching attempted.
  - not-needed: exact matching satisfied behavior and similarity expansion was not invoked.

## Match Type Semantics

- exact-primary
- exact-secondary
- similar-primary
- similar-secondary

Priority order:
1. exact-primary
2. exact-secondary
3. similar-primary
4. similar-secondary

## Scenario Examples

### No exact match, similar exists

Request:

```json
{
  "technologies": ["angular"]
}
```

Expected behavior:
- Exact angular matches are empty.
- OpenAI-derived similar technologies include frontend-related options such as react.
- Similar match suggestions are returned with similarityReason and matchedVia.

### Mixed exact and similar response

Request:

```json
{
  "technologies": ["react"]
}
```

Expected behavior:
- exact-primary and exact-secondary matches appear before similar-* matches.
- Every returned suggestion has the same field set.
- If similar expansion is used, similarityStatus is success.

### Exact-only response

Request:

```json
{
  "technologies": ["python"]
}
```

Expected behavior:
- Exact matches are returned with matchType exact-primary/exact-secondary.
- matchedVia equals python for each suggestion.
- similarityReason is null for exact suggestions.
- similarityStatus is not-needed when expansion is skipped.

### AI unavailable fallback

Request:

```json
{
  "technologies": ["angular"]
}
```

Expected behavior:
- If OpenAI integration is unavailable, response still returns 200.
- similarityStatus is unavailable for angular.
- suggestions includes exact matches only (or empty array if none).

## Error Responses

- 422 validation error when request body is missing or invalid.
- 200 with empty suggestions when no exact or similar matches can be produced.
