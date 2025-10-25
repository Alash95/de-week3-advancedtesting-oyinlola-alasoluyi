import datetime
from dataclasses import dataclass

@dataclass
class ShopLink:
    order_id: str
    timestamp: str
    item: str
    quantity: float
    price: float
    total: float
    payment_status: str