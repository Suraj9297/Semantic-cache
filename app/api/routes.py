from fastapi import APIRouter

from app.api.schemas import QueryRequest, QueryResponse
from app.cache.semantic_cache import search_cache, store_cache
from app.services.llm_service import generate_response

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def process_query(request: QueryRequest):

    result = search_cache(request.query)

    if result:
        return QueryResponse(
            query=request.query,
            response=result["response"],
            cache_hit=True,
            similarity=result["similarity"]
        )

    answer = generate_response(request.query)

    store_cache(request.query, answer)

    return QueryResponse(
        query=request.query,
        response=answer,
        cache_hit=False,
        similarity=None
    )