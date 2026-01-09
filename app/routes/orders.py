from fastapi import APIRouter, HTTPException
from uuid import uuid4
from app.models import OrderRequest
from app.database import orders, trades, portfolio

router = APIRouter()

@router.post("/orders")
def place_order(order: OrderRequest):
    if order.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")

    order_id = str(uuid4())
    status = "EXECUTED" if order.order_type == "MARKET" else "PLACED"

    orders[order_id] = {
        "order_id": order_id,
        "symbol": order.symbol,
        "quantity": order.quantity,
        "status": status
    }

    if status == "EXECUTED":
        trades.append(orders[order_id])
        portfolio[order.symbol] = portfolio.get(order.symbol, 0) + order.quantity

    return orders[order_id]
