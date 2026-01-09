from fastapi import APIRouter
from app.database import trades

router = APIRouter()

@router.get("/trades")
def get_trades():
    return trades
