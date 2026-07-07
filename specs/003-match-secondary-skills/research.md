# Research: Match Secondary Skills

## Decisions

### Decision: Keep current stack and architecture unchanged
Rationale: The requested enhancement is matching logic expansion, not platform change. Existing React + FastAPI + in-memory dataset already supports this.
Alternatives considered:
- Add database-backed skill index: rejected as unnecessary complexity for v1.
- Add search engine integration: rejected because current dataset and scope are small.

### Decision: Expand matching to evaluate both primary and secondary skill arrays per employee
Rationale: Directly satisfies the feature requirement while preserving existing request/response schema.
Alternatives considered:
- Create a new endpoint for secondary matching: rejected to avoid API fragmentation.
- Return separate primary and secondary lists: rejected because current grouped response can express match type.

### Decision: Use deterministic ranking with priority buckets (primary first, secondary-only next)
Rationale: Preserves confidence in top results and aligns with existing ranking expectations.
Alternatives considered:
- Score-based weighted ranking without fixed buckets: rejected because behavior may become less predictable.
- Random tie-breaking among same-priority matches: rejected because non-deterministic ordering harms testability.

### Decision: De-duplicate employee suggestions per technology before truncation
Rationale: A user should not see duplicate employees even if both primary and secondary skills match the same technology.
Alternatives considered:
- Keep duplicates and annotate each reason: rejected due to poor UX and wasted suggestion slots.
- Collapse duplicates after top-N limit: rejected because it can incorrectly reduce final suggestion count.

### Decision: Preserve existing API contract and UI contract
Rationale: Current schema already includes matchType and matchedSkill fields needed for this enhancement.
Alternatives considered:
- Add new response fields for secondary metadata: rejected as unnecessary for requested scope.

## Implementation Notes

- Candidate assembly now evaluates both primarySkills and secondarySkills for each employee.
- Candidate de-duplication is enforced per technology by employeeId before truncation.
- Ranking uses explicit priority buckets (primary first, secondary second) and employeeId tie-break ordering.
- Per-technology result limit remains unchanged and is applied after ranking.
