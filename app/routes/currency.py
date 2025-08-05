# Se define un endpoint para convertir divisas usando ExchangeRate API
from fastapi import APIRouter
from app.services.currency_service import convert_currency

router = APIRouter()

@router.get("/")
def currency_exchange(from_currency: str, to_currency: str, amount: float = 1.0):
    return convert_currency(from_currency.upper(), to_currency.upper(), amount)