"""Employee suggestion service with deterministic exact/similar matching."""

from typing import Any, Dict, List, Optional

from ..models.schemas import EmployeeSuggestion, TechnologyResult
from .employee_data import get_all_employees
from .normalization import normalize_technology
from .openai_similarity_service import get_openai_similarity_expansion

MATCH_PRIORITY = {
    "exact-primary": 0,
    "exact-secondary": 1,
    "similar-primary": 2,
    "similar-secondary": 3,
}


def _find_first_matching_skill(skills: List[str], technology_normalized: str) -> Optional[str]:
    """Return the first skill that matches a normalized technology value."""
    for skill in skills:
        if normalize_technology(skill) == technology_normalized:
            return skill
    return None


def _build_skill_catalog() -> List[str]:
    seen = set()
    catalog = []

    for employee in get_all_employees():
        for skill in employee["primarySkills"] + employee["secondarySkills"]:
            normalized = normalize_technology(skill)
            if normalized and normalized not in seen:
                seen.add(normalized)
                catalog.append(skill)

    return catalog


def _build_candidates_for_technology(
    requested_technology: str,
    technology_to_match: str,
    match_source: str,
    similarity_reason: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Build one candidate per employee for a specific technology source."""
    technology_normalized = normalize_technology(technology_to_match)
    requested_normalized = normalize_technology(requested_technology)
    candidates: Dict[str, Dict[str, Any]] = {}

    for employee in get_all_employees():
        employee_id = employee["employeeId"]
        primary_match = _find_first_matching_skill(employee["primarySkills"], technology_normalized)
        secondary_match = _find_first_matching_skill(employee["secondarySkills"], technology_normalized)

        if not primary_match and not secondary_match:
            continue

        skill_type = "primary" if primary_match else "secondary"
        match_type = f"{match_source}-{skill_type}"
        matched_skill = primary_match or secondary_match

        if match_source == "exact":
            matched_via = requested_normalized
            reason = None
        else:
            matched_via = technology_normalized
            reason = similarity_reason or f"{technology_normalized} is related to {requested_normalized}"

        existing = candidates.get(employee_id)
        if not existing or MATCH_PRIORITY[match_type] < MATCH_PRIORITY[existing["matchType"]]:
            candidates[employee_id] = {
                "employee": employee,
                "matchType": match_type,
                "matchedSkill": matched_skill,
                "matchedVia": matched_via,
                "similarityReason": reason,
            }

    return list(candidates.values())


def _merge_candidates(candidate_groups: List[List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
    merged: Dict[str, Dict[str, Any]] = {}

    for group in candidate_groups:
        for candidate in group:
            employee_id = candidate["employee"]["employeeId"]
            existing = merged.get(employee_id)
            if not existing or MATCH_PRIORITY[candidate["matchType"]] < MATCH_PRIORITY[existing["matchType"]]:
                merged[employee_id] = candidate

    merged_list = list(merged.values())
    merged_list.sort(
        key=lambda match: (
            MATCH_PRIORITY[match["matchType"]],
            match["employee"]["employeeId"],
        )
    )
    return merged_list


def find_matching_employees(technology: str) -> TechnologyResult:
    """Find deterministically ranked exact/similar employee suggestions for a technology."""
    exact_candidates = _build_candidates_for_technology(
        requested_technology=technology,
        technology_to_match=technology,
        match_source="exact",
    )

    should_expand = len(exact_candidates) < 2
    similarity_status = "not-needed"
    similar_candidate_groups: List[List[Dict[str, Any]]] = []

    if should_expand:
        expansion = get_openai_similarity_expansion(technology, _build_skill_catalog())
        if expansion.status == "success":
            similarity_status = "success"
            for related_technology in expansion.relatedTechnologies:
                similar_candidate_groups.append(
                    _build_candidates_for_technology(
                        requested_technology=technology,
                        technology_to_match=related_technology,
                        match_source="similar",
                        similarity_reason=expansion.rationaleByTechnology.get(related_technology),
                    )
                )
        else:
            similarity_status = "unavailable"

    candidates = _merge_candidates([exact_candidates] + similar_candidate_groups)

    suggestions = [
        EmployeeSuggestion(
            employeeId=match["employee"]["employeeId"],
            name=match["employee"]["name"],
            matchType=match["matchType"],
            matchedSkill=match["matchedSkill"],
            matchedVia=match["matchedVia"],
            similarityReason=match["similarityReason"],
        )
        for match in candidates
    ]

    return TechnologyResult(
        technology=technology,
        similarityStatus=similarity_status,
        suggestions=suggestions,
    )


def get_suggestions_for_technologies(technologies: List[str]) -> List[TechnologyResult]:
    """Get grouped suggestion results for each requested technology."""
    return [find_matching_employees(tech) for tech in technologies]
