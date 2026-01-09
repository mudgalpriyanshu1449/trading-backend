import os

folders = [
    "app/routes",
    "sdk"
]

files = {
    "app/main.py": """from fastapi import FastAPI
from app.routes import instruments, orders, trades, portfolio

app = FastAPI(title="Mini Trading Backend")

app.include_router(instruments.router, prefix="/api/v1")
app.include_router(orders.router, prefix="/api/v1")
app.include_router(trades.router, prefix="/api/v1")
app.include_router(portfolio.router, prefix="/api/v1")
""",

    "app/database.py": """instruments = [
    {"symbol": "TCS", "price": 3850},
    {"symbol": "INFY", "price": 1550},
    {"symbol": "RELIANCE", "price": 2800},
]

orders = {}
trades = []
portfolio = {}
""",

    "app/models.py": """from pydantic import BaseModel
from typing import Optional

class OrderRequest(BaseModel):
    symbol: str
    side: str
    order_type: str
    quantity: int
    price: Optional[float] = None
""",

    "app/routes/instruments.py": """from fastapi import APIRouter
from app.database import instruments

router = APIRouter()

@router.get("/instruments")
def get_instruments():
    return instruments
""",

    "app/routes/orders.py": """from fastapi import APIRouter, HTTPException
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
""",

    "app/routes/trades.py": """from fastapi import APIRouter
from app.database import trades

router = APIRouter()

@router.get("/trades")
def get_trades():
    return trades
""",

    "app/routes/portfolio.py": """from fastapi import APIRouter
from app.database import portfolio

router = APIRouter()

@router.get("/portfolio")
def get_portfolio():
    return portfolio
""",

    "sdk/trading_sdk.py": """import requests

class TradingSDK:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_instruments(self):
        return requests.get(f"{self.base_url}/api/v1/instruments").json()

    def place_order(self, payload):
        return requests.post(f"{self.base_url}/api/v1/orders", json=payload).json()
""",

    "requirements.txt": "fastapi\nuvicorn\npydantic\nrequests\n",

    "README.md": "# Mini Trading Backend\n\nRun using FastAPI"
}

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for path, content in files.items():
    with open(path, "w") as f:
        f.write(content)

print("✅ Project structure created successfully")
