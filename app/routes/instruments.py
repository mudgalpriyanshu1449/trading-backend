from fastapi import APIRouter
from app.database import instruments

router = APIRouter()

@router.get("/instruments")
def get_instruments():
    return instruments
