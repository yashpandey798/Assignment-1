from fastapi import APIRouter
from fastapi.responses import JSONResponse
from services.device_service import check_and_notify

router = APIRouter()

@router.get("/deviceConfigNotification", summary="Check and Send Config Change Notifications")
def device_config_notification():
    """
    Checks all devices where config_changed = True.
    Triggers JSON notification for each changed device.
    Called by batch job when config_changed is set to True.
    """
    result = check_and_notify()
    return JSONResponse(result)