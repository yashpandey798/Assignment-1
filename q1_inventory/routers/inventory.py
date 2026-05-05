from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse
from services.inventory_service import get_inventory_details

router = APIRouter()

@router.get("/getInventoryDetails", summary="Fetch Inventory Details")
def fetch_inventory_details(
    start_date: str = Query(..., description="Start date (YYYY-MM-DD)", example="2024-01-01"),
    end_date: str = Query(..., description="End date (YYYY-MM-DD)", example="2024-12-31")
):
    """
    Bring all inventory records between start_date and end_date,
    along with their details (JOIN via relationship)
    Example: GET /getInventoryDetails?start_date=2024-01-01&end_date=2024-12-31
    """
    result = get_inventory_details(start_date, end_date)
    return JSONResponse({
        "total": len(result),
        "start_date": start_date,
        "end_date": end_date,
        "inventory": result
    })