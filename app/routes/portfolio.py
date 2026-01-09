from fastapi import APIRouter
from app.database import portfolio

router = APIRouter()

@router.get("/portfolio")
def get_portfolio():
    return portfolio
