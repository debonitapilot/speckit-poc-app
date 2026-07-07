"""
Normalization and de-duplication utilities for technology inputs.
"""

def normalize_technology(tech: str) -> str:
    """
    Normalize a technology string: trim whitespace and convert to lowercase.
    """
    return tech.strip().lower()

def normalize_and_dedupe(technologies: list[str]) -> list[str]:
    """
    Normalize a list of technologies and remove duplicates.
    
    - Trims whitespace
    - Converts to lowercase for comparison
    - Removes empty strings
    - De-duplicates while preserving original casing of first occurrence
    
    Returns list of unique, normalized technology names.
    """
    seen = set()
    result = []
    
    for tech in technologies:
        # Skip empty/whitespace-only strings
        stripped = tech.strip()
        if not stripped:
            continue
        
        # Use lowercase for duplicate detection
        normalized = stripped.lower()
        
        if normalized not in seen:
            seen.add(normalized)
            # Keep original casing of first occurrence
            result.append(stripped)
    
    return result


def normalize_technology_list_for_matching(technologies: list[str]) -> list[str]:
    """Normalize a list of technology names for deterministic matching."""
    seen = set()
    normalized_result = []

    for tech in technologies:
        normalized = normalize_technology(tech)
        if not normalized:
            continue
        if normalized in seen:
            continue
        seen.add(normalized)
        normalized_result.append(normalized)

    return normalized_result
