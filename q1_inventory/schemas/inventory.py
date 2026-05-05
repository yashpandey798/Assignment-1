from pydantic import BaseModel
from typing import List

class InventoryDetailSchema(BaseModel):
    id: int
    inventory_id: int
    inventory_details: str

class InventorySchema(BaseModel):
    id: int
    purchase_dt: str
    cost: float
    details: List[InventoryDetailSchema]