# Research: AI-Assisted Similar Technology Matching

## Decisions

### Decision: Keep existing React + FastAPI architecture and add AI similarity as a backend service integration
Rationale: The constitution requires minimal stack changes and current API/frontend flow already supports grouped technology results.
Alternatives considered:
- Add a new microservice for AI ranking: rejected as unnecessary complexity for current scope.
- Move similarity logic to frontend: rejected due to API-key exposure and inconsistent behavior risk.

### Decision: Use OpenAI API to infer related technologies from user input before candidate retrieval
Rationale: User explicitly requested OpenAI API and AI-assisted similarity (for example, Angular input returning React-skilled employees).
Alternatives considered:
- Static technology synonym map only: rejected because it is brittle and costly to maintain.
- Embeddings/vector database approach: rejected as out of scope for in-memory v1 and no-database constraint.

### Decision: Keep a deterministic, bounded JSON contract from AI output
Rationale: Existing backend and frontend depend on predictable schemas; the AI response must be normalized into a strict internal structure before merging results.
Alternatives considered:
- Pass-through freeform AI text directly to UI: rejected because it is not contract-safe.
- Let AI return final user-facing text only: rejected because the product needs structured employee suggestions.

### Decision: Preserve exact-match-first ordering and annotate similar matches with rationale
Rationale: Primary feature value is trust and explainability; exact matches should remain top-priority while similar matches provide fallback discovery.
Alternatives considered:
- Mix exact and similar by AI confidence alone: rejected because deterministic ranking and business expectations require exact-first behavior.
- Return only similar matches when no exact found: rejected because mixed scenarios should still surface exact candidates clearly.

### Decision: Implement graceful degradation when OpenAI is unavailable
Rationale: Feature must remain usable with exact matching even during transient AI failures.
Alternatives considered:
- Fail entire request when AI fails: rejected due to poor reliability.
- Silent fallback with no status: rejected because clients need explicit signal that similarity expansion was unavailable.

### Decision: Keep in-memory employee data and no persistence changes
Rationale: Constitution explicitly mandates in-memory only for v1.
Alternatives considered:
- Persist AI-expanded mappings in database/cache: rejected as out of scope and constitution misaligned.
