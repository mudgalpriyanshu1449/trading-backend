from pydantic import BaseModel
from typing import Optional

class OrderRequest(BaseModel):
    symbol: str
    side: str
    order_type: str
    quantity: int
    price: Optional[float] = None
