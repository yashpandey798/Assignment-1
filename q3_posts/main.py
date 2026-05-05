from fastapi import FastAPI
from routers import posts

app = FastAPI(title="Q3 - Posts API with Pagination")

app.include_router(posts.router, prefix="", tags=["Posts"])