import json
import os
from typing import Dict, List, Literal

from pydantic import BaseModel

from .normalization import normalize_technology, normalize_technology_list_for_matching

try:
    from openai import OpenAI
except Exception:
    OpenAI = None


SimilarityServiceStatus = Literal["success", "unavailable", "invalid-response"]


class SimilarityExpansion(BaseModel):
    requestedTechnology: str
    relatedTechnologies: List[str]
    provider: Literal["openai"] = "openai"
    status: SimilarityServiceStatus
    rationaleByTechnology: Dict[str, str]


def _build_prompt(requested_technology: str, available_technologies: List[str]) -> str:
    catalog_hint = ", ".join(available_technologies[:60]) if available_technologies else ""
    catalog_line = (
        f" For context, here are technologies present in the talent pool: {catalog_hint}."
        " Prefer these when strongly relevant, but freely suggest others if they are closely related by domain."
    ) if catalog_hint else ""
    return (
        "Return JSON only with keys relatedTechnologies and rationaleByTechnology. "
        f"Suggest up to 6 technologies that are similar to '{requested_technology}' that a software developer would know."
        f"{catalog_line}"
        " Use lowercase technology names in relatedTechnologies. "
        "rationaleByTechnology must map each related technology to a one-sentence explanation of the similarity."
    )


def get_openai_similarity_expansion(
    requested_technology: str,
    available_technologies: List[str],
) -> SimilarityExpansion:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or OpenAI is None:
        return SimilarityExpansion(
            requestedTechnology=normalize_technology(requested_technology),
            relatedTechnologies=[],
            status="unavailable",
            rationaleByTechnology={},
        )

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    normalized_requested = normalize_technology(requested_technology)
    normalized_available = normalize_technology_list_for_matching(available_technologies)

    if not normalized_available:
        return SimilarityExpansion(
            requestedTechnology=normalized_requested,
            relatedTechnologies=[],
            status="invalid-response",
            rationaleByTechnology={},
        )

    prompt = _build_prompt(normalized_requested, normalized_available)

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=model,
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": "You classify software technology similarity and return strict JSON only.",
                },
                {"role": "user", "content": prompt},
            ],
        )

        content = response.choices[0].message.content if response.choices else ""
        if not content:
            raise ValueError("OpenAI response content is empty")

        payload = json.loads(content)
        ai_related = payload.get("relatedTechnologies")
        ai_rationales = payload.get("rationaleByTechnology")

        if not isinstance(ai_related, list) or not isinstance(ai_rationales, dict):
            raise ValueError("OpenAI response JSON does not match expected schema")

        normalized_related = normalize_technology_list_for_matching(
            [tech for tech in ai_related if isinstance(tech, str)]
        )

        filtered_related = [
            tech for tech in normalized_related if tech != normalized_requested
        ]

        filtered_rationales: Dict[str, str] = {}
        for tech in filtered_related:
            reason = ai_rationales.get(tech)
            if isinstance(reason, str) and reason.strip():
                filtered_rationales[tech] = reason.strip()

        return SimilarityExpansion(
            requestedTechnology=normalized_requested,
            relatedTechnologies=filtered_related,
            status="success",
            rationaleByTechnology=filtered_rationales,
        )
    except Exception:
        return SimilarityExpansion(
            requestedTechnology=normalized_requested,
            relatedTechnologies=[],
            status="unavailable",
            rationaleByTechnology={},
        )
