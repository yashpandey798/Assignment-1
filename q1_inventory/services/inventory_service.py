from datetime import date
from typing import List

# Simulated database (real mai MySQL hoga)
INVENTORY_DB = [
    {"id": 1, "purchase_dt": "2024-01-15", "cost": 2500.00},
    {"id": 2, "purchase_dt": "2024-03-20", "cost": 1500.00},
    {"id": 3, "purchase_dt": "2024-06-10", "cost": 3200.00},
    {"id": 4, "purchase_dt": "2024-09-05", "cost": 800.00},
    {"id": 5, "purchase_dt": "2024-11-22", "cost": 4100.00},
]

INVENTORY_DETAILS_DB = [
    {"id": 1, "inventory_id": 1, "inventory_details": "Dell Laptop XPS 15"},
    {"id": 2, "inventory_id": 1, "inventory_details": "Laptop Charger"},
    {"id": 3, "inventory_id": 2, "inventory_details": "Office Chair"},
    {"id": 4, "inventory_id": 3, "inventory_details": "MacBook Pro M3"},
    {"id": 5, "inventory_id": 4, "inventory_details": "USB Hub"},
    {"id": 6, "inventory_id": 5, "inventory_details": "Standing Desk"},
]

def get_inventory_details(start_date: str, end_date: str):
    start = date.fromisoformat(start_date)
    end = date.fromisoformat(end_date)

    result = []
    for inv in INVENTORY_DB:
        inv_date = date.fromisoformat(inv["purchase_dt"])
        if start <= inv_date <= end:
            details = [
                d for d in INVENTORY_DETAILS_DB
                if d["inventory_id"] == inv["id"]
            ]
            result.append({
                "id": inv["id"],
                "purchase_dt": inv["purchase_dt"],
                "cost": inv["cost"],
                "details": details
            })
    return result