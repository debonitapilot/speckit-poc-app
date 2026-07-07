# Research: Return All Matches

## Decisions

### Decision: Remove per-technology top-3 truncation while preserving deterministic order
Rationale: The user requirement explicitly requests every matched employee rather than a capped shortlist.
Alternatives considered:
- Keep top-3 cap and add optional expand mode: rejected because it does not satisfy the default completeness requirement.
- Keep top-3 for performance and add warning: rejected because omitted matches are unacceptable for this feature.

### Decision: Keep current stack and endpoint unchanged
Rationale: This is a ranking/output-volume rule change and does not require architecture or API surface changes.
Alternatives considered:
- Add a new endpoint for full results: rejected to avoid contract fragmentation.
- Add query parameters for result limit: rejected because requested default behavior is full results.

### Decision: Preserve primary-first deterministic ranking across full result sets
Rationale: Larger lists still need predictable ordering to remain trustworthy and testable.
Alternatives considered:
- Pure alphabetical ordering: rejected because it loses match-priority semantics.
- Weighted scoring model: rejected due to additional complexity and unclear user value for current scope.

### Decision: Preserve per-technology de-duplication by employee
Rationale: A single employee should not appear twice in one technology result group even when both primary and secondary match.
Alternatives considered:
- Emit duplicate rows for each matching reason: rejected due to noisy UX and ambiguous ranking.

### Decision: Preserve existing input normalization and grouped response shape
Rationale: Existing frontend flow expects grouped results by technology and current request schema.
Alternatives considered:
- Redesign response shape for pagination: rejected as out of scope for this feature.
