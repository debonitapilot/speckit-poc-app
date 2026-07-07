from fastapi import APIRouter
from ...models.schemas import SuggestionsRequest, SuggestionsResponse
from ...services.normalization import normalize_and_dedupe
from ...services.suggestion_service import get_suggestions_for_technologies

router = APIRouter()

@router.post("/suggestions", response_model=SuggestionsResponse)
async def get_suggestions(request: SuggestionsRequest):
    """
    Get employee suggestions for requested technologies.

    Returns all deterministically ranked employees per technology with explanations.
    """
    # Normalize and de-duplicate technologies
    normalized_techs = normalize_and_dedupe(request.technologies)
    
    # Get suggestions for each technology
    results = get_suggestions_for_technologies(normalized_techs)
    
    return SuggestionsResponse(results=results)
