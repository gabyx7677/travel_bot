# Se importa el módulo requests para realizar peticiones HTTP
import requests

# Se importa os para acceder a variables de entorno
import os

# Se importa load_dotenv para cargar las variables definidas en el archivo .env
from dotenv import load_dotenv

# Se cargan las variables de entorno desde el archivo .env
load_dotenv()

# Se obtiene la clave de API de OpenWeatherMap desde las variables de entorno
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


# Se define una función que consulta el clima de una ciudad usando OpenWeatherMap
def get_weather(city: str, country_code: str):
    
    # Se construye la URL con la ciudad, el país, la API key y unidades en grados Celsius
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city},{country_code}&appid={WEATHER_API_KEY}&units=metric"

    # Se realiza la petición GET a la API de clima
    response = requests.get(url)

    # Si la respuesta es exitosa (código 200), se procesan los datos
    if response.status_code == 200:
        data = response.json()

        # Se devuelve un diccionario con los datos relevantes del clima
        return {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "weather": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }

    # Si ocurre un error, se devuelve un mensaje de error
    else:
        return {"error": "No se pudo obtener el clima"}
