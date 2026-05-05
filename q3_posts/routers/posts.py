from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse
from services.posts_service import get_posts_paginated

router = APIRouter()

@router.get("/getPostsUploaded", summary="Get Posts with Cursor Pagination")
def get_posts(
    cursor: int = Query(0, description="Last seen post ID (start from 0)"),
    page_size: int = Query(20, description="Number of posts per page (max 100)")
):
    """
    Solution for DB timeout on large datasets.
    Strategy: Cursor-based pagination instead of OFFSET.
    WHERE id > cursor ORDER BY id LIMIT page_size
    """
    if page_size > 100:
        page_size = 100
    result = get_posts_paginated(cursor, page_size)
    return JSONResponse(result)