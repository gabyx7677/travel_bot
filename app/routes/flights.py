# Se define un endpoint para obtener vuelos usando una API externa
from fastapi import APIRouter
from app.services.flight_service import get_flights

router = APIRouter()

@router.get("/")
def search_flights(origin: str, destination: str, date: str):
    return get_flights(origin, destination, date)