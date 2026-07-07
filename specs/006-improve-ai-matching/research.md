# Research: Improve AI Similarity Matching

## Decisions

### Decision: Change AI prompt from hard catalog-constraint to soft domain-reasoning hint

Rationale: The current prompt tells the model to select from a fixed list of employee skills. When the user enters "ember" (absent from the catalog), the model cannot identify related technologies because the catalog instruction makes it look for "ember" in the list rather than reasoning about frontend framework similarity. Changing to a soft hint allows the model to reason freely about technology domain and use the catalog only as a preference signal.

Alternatives considered:
- Remove catalog from prompt entirely: would work but misses the opportunity to bias the model toward technologies that employees actually have, reducing irrelevant suggestions for common inputs.
- Add "ember" to the employee dataset: rejected — misses the point; users need results for any unlisted technology, not just ember.

### Decision: Remove the `available_set` post-processing filter

Rationale: The filter `tech in available_set` discards AI-suggested technologies not already in the employee skill catalog. This was intended to prevent irrelevant suggestions but has the side effect of silently discarding valid suggestions for any technology whose name is absent from the catalog. The correct safety net is the employee matcher itself — if no employee has skill X, no candidates are produced for X, which is the desired behavior.

Alternatives considered:
- Replace filter with fuzzy/partial match against catalog: over-engineered for the actual failure mode and adds non-determinism.
- Keep filter but pre-populate catalog with synonyms: requires ongoing maintenance of synonym mappings.

### Decision: Keep the catalog as a soft context hint in the prompt

Rationale: For well-known technologies already in the employee dataset (e.g., "react"), giving the model the catalog helps it prefer technologies that employees actually have. This improves suggestion relevance for the majority of inputs while not blocking results for unknown inputs.

Alternatives considered:
- Remove catalog from prompt entirely: accepted as viable but slightly reduces quality for common inputs.

### Decision: No changes to suggestion_service.py, schemas, frontend, or API contract

Rationale: The pipeline after `get_openai_similarity_expansion()` is correct. `_build_candidates_for_technology()` already handles the case where a related technology matches zero employees by returning an empty list. Merging and ranking work correctly across zero-candidate groups.

Alternatives considered:
- Modify `should_expand` threshold in `suggestion_service.py`: not needed; the threshold of <2 exact matches already fires for "ember" (which has 0).
