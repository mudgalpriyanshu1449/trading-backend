from fastapi import FastAPI
from app.routes import instruments, orders, trades, portfolio

app = FastAPI(title="Mini Trading Backend")

app.include_router(instruments.router, prefix="/api/v1")
app.include_router(orders.router, prefix="/api/v1")
app.include_router(trades.router, prefix="/api/v1")
app.include_router(portfolio.router, prefix="/api/v1")
