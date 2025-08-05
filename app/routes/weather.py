# Se define un endpoint que devuelve el clima actual de una ciudad
from fastapi import APIRouter
from app.services.weather_service import get_weather

router = APIRouter()

@router.get("/")
def current_weather(city: str, country_code: str = "us"):
    return get_weather(city, country_code)