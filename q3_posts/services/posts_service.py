# Simulated large database of posts
POSTS_DB = [
    {"id": i, "post_by": f"user_{i}", "post_dt": f"2024-{(i%12)+1:02d}-01", "post_details": f"Post content number {i}"}
    for i in range(1, 501)  # 500 posts simulate kiye hain
]

def get_posts_paginated(cursor: int = 0, page_size: int = 20):
    """
    Cursor-based pagination:
    - WHERE id > cursor ORDER BY id LIMIT page_size
    - Faster than OFFSET for large datasets
    """
    filtered = [p for p in POSTS_DB if p["id"] > cursor]
    page_data = filtered[:page_size]

    has_more = len(filtered) > page_size
    next_cursor = page_data[-1]["id"] if page_data and has_more else 0

    return {
        "data": page_data,
        "fetched": len(page_data),
        "page_size": page_size,
        "has_more": has_more,
        "next_cursor": next_cursor,
        "next_url": f"/getPostsUploaded?cursor={next_cursor}&page_size={page_size}" if has_more else ""
    }