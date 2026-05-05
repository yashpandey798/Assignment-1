from fastapi import FastAPI
from routers import inventory

app = FastAPI(title="Q1 - Inventory Report API")

app.include_router(inventory.router, prefix="/api", tags=["Inventory"])