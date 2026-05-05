from fastapi import FastAPI
from routers import devices

app = FastAPI(title="Q2 - Device Config Notification API")

app.include_router(devices.router, prefix="/api", tags=["Devices"])