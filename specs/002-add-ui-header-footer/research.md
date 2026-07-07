# Research: Header Footer UI Refresh

## Decisions

### Decision: Keep this feature frontend-only with no API contract change
Rationale: The request targets page realism and framing (header/footer), while existing suggestion functionality already works and should stay stable.
Alternatives considered:
- Extend backend metadata API for header/footer content: rejected as unnecessary for v1.
- Rework result model to include presentation hints: rejected because UI framing does not require data model changes.

### Decision: Use semantic landmarks for page framing
Rationale: A header/main/footer structure improves accessibility, discoverability, and "real-world" layout conventions with minimal complexity.
Alternatives considered:
- Generic div-based sections: rejected because it weakens accessibility semantics.
- Sticky/fixed header/footer by default: rejected to avoid overlap risk and unnecessary complexity.

### Decision: Preserve existing submit and results flow unchanged
Rationale: The feature is visual in scope; preserving parsing, validation, loading, and result rendering avoids behavioral regression.
Alternatives considered:
- Combining layout refresh with form flow redesign: rejected as out of scope for this request.

### Decision: Implement responsive polish via existing CSS only
Rationale: Current stack already supports this enhancement; no additional styling framework is needed.
Alternatives considered:
- Add a CSS framework or component library: rejected due to constitution guidance on minimal dependencies.
- Add animation libraries: rejected; basic CSS transitions are sufficient.
