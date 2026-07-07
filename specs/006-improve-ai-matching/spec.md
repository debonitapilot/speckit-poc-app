# Feature Specification: Improve AI Similarity Matching

**Feature Branch**: `006-improve-ai-matching`

**Created**: 2026-06-19

**Status**: Draft

**Input**: User description: "this is not working as expected because It is matching the technologies values from the data only, no AI interference is there as I entered ember as a front end technology as that was not present in the data it was not giving the result but it should give me results of other employees who has some skill in front end tech"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Receive Results for Unlisted Technologies via AI Domain Reasoning (Priority: P1)

As a hiring requester, when I enter a technology that no employee holds in their profile, I want the system to use AI to identify the technology's domain and return employees with related domain skills, so I always get meaningful candidates instead of a blank result.

**Why this priority**: The entire value of AI-assisted matching is lost if the user still receives zero results for unknown technologies. This is the core gap reported: "ember" produces no output despite multiple employees holding equivalent frontend skills.

**Independent Test**: Enter "ember" (not present in any employee skill profile) and verify that employees with React, Angular, or Vue knowledge are returned with a clear indication they were matched through domain similarity.

**Acceptance Scenarios**:

1. **Given** the user enters "ember" (an unknown/unlisted frontend technology), **When** the request is submitted, **Then** the system returns employees with similar frontend framework skills and each result includes an explanation of the similarity.
2. **Given** the user enters any technology completely absent from the employee skill catalog, **When** the request is submitted, **Then** the AI is invoked to reason about the technology's domain and returns relevant candidates from that domain.
3. **Given** the AI service is unavailable, **When** the user enters an unknown technology, **Then** the system returns a clear no-match response with a status message indicating similarity matching was unavailable.

---

### User Story 2 - AI Expands Beyond Catalog-Only Constraint (Priority: P2)

As a hiring requester, I want the AI to suggest employee-relevant technologies based on knowledge of the broader technology ecosystem, not only based on technologies that already exist in the employee profiles, so novel or niche technology requests still produce useful results.

**Why this priority**: The current restriction filters AI output to only technologies already present in the skill catalog. For technologies that are entirely absent (like "ember"), this produces zero candidates even when the AI correctly identifies related technologies, because "ember" itself is not in the catalog.

**Independent Test**: Enter a niche or uncommon technology that is absent from all employee profiles but belongs to a recognizable domain (e.g., "ember", "lit", "preact"). Verify the system still surfaces employees from the correct technology domain.

**Acceptance Scenarios**:

1. **Given** the AI identifies "react" and "angular" as related to "ember", **When** the results are assembled, **Then** employees with "react" or "angular" skills are included even if "ember" itself is absent from the catalog.
2. **Given** the AI correctly identifies the domain of an unknown technology, **When** the system matches related technologies, **Then** the match quality prioritizes domain-accurate related technologies over superficial or unrelated catalog entries.

---

### User Story 3 - Clear Transparency When AI Is Used or Unavailable (Priority: P3)

As a user, I want to understand whether my results included AI-assisted similarity matching or fell back to exact-only matching, so I can interpret confidence of the results appropriately.

**Why this priority**: Users who receive results for "ember" need to know they are React/Angular employees matched by similarity, not exact ember developers.

**Independent Test**: Submit "ember" and verify the response includes a field or label that signals similarity was used and includes a reason for each match. Then disable AI key and verify a clear unavailability status appears.

**Acceptance Scenarios**:

1. **Given** similar-match results are returned, **When** the results are displayed, **Then** each card shows which technology was matched and why it is considered similar.
2. **Given** the AI service key is not configured, **When** the user submits a technology not in the catalog, **Then** the response clearly states similarity matching was unavailable and no misleading results are shown.

---

### Edge Cases

- What happens when the AI identifies related technologies that also have no employee matches?
- What happens when "ember" matches employees through both exact-none and similar-domain paths for multiple related technologies?
- How does the system prevent the AI from returning unrelated or tangentially-linked technologies for a niche input?
- What happens if the AI is available but returns an empty or malformed related-technologies list?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST invoke AI similarity expansion for any technology that has fewer than 2 exact employee matches, including technologies completely absent from the employee skill catalog.
- **FR-002**: System MUST NOT restrict AI-derived related technologies solely to technologies that already appear in the employee skill catalog; it MUST allow the AI to suggest any plausible related technology and then search for employees with those skills.
- **FR-003**: System MUST use AI to reason about the broader domain of the requested technology (e.g., frontend frameworks, backend runtimes, data tools) when generating related technology suggestions.
- **FR-004**: System MUST return all employees whose skills match any AI-derived related technology, clearly labeling each result as a similar match with the matched technology and a reason.
- **FR-005**: System MUST preserve the existing exact-match-first ranking so exact matches always appear before similar-domain matches.
- **FR-006**: System MUST continue returning a successful response with an explicit similarity status even when the AI service is unavailable, without breaking the existing exact-match path.
- **FR-007**: System MUST ensure each employee appears at most once per requested technology group in the final response.
- **FR-008**: System MUST include a user-readable explanation for each similar-domain result that describes why the related technology was considered equivalent.
- **FR-009**: System MUST preserve deterministic result ordering across repeated identical requests.
- **FR-010**: System MUST clearly signal in the response when no AI expansion was possible and no similar employees could be found.

### Key Entities *(include if feature involves data)*

- **Technology Request**: User-provided technology string, including ones absent from the skill catalog.
- **AI Domain Expansion**: AI-generated list of technologies related to the requested input, derived from reasoning about technology domains rather than catalog filtering.
- **Suggestion Result**: Employee recommendation with match type, matched skill, matched-via technology, and human-readable similarity reason.
- **Similarity Status**: Per-technology status indicating whether AI expansion succeeded, was unnecessary, or was unavailable.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For technologies absent from the employee skill catalog, the system returns relevant similar-domain employees in at least 90% of tested cases when the AI service is available.
- **SC-002**: 100% of similar-domain results include an explicit match label and a user-readable explanation of the similarity relationship.
- **SC-003**: In regression testing, all existing exact-match behavior remains unchanged in 100% of previously passing scenarios.
- **SC-004**: When the AI service is unavailable, 100% of responses still return correctly with a clear unavailability status and no application errors.

## Assumptions

- The OpenAI API key will be configured in the backend environment for full feature activation; the fallback behavior (returning unavailable status) covers the no-key scenario.
- The AI is expected to understand common technology domains (frontend frameworks, backend runtimes, data/ML tools, mobile SDKs) and return plausible related technologies.
- Existing employee skill data does not need to change; the enhancement is entirely in the matching pipeline behavior.
- Response structure and existing frontend rendering do not require redesign; only the matching logic and similarity expansion criteria change.
