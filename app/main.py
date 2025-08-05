# Se crea la instancia principal de la API y se importan las rutas disponibles
from fastapi import FastAPI
from app.routes import flights, weather, currency, chat

app = FastAPI(title="TravelBot AI")

# Registro de rutas
app.include_router(flights.router, prefix="/flights")
app.include_router(weather.router, prefix="/weather")
app.include_router(currency.router, prefix="/currency")
app.include_router(chat.router, prefix="/chat", tags=["Chat"])