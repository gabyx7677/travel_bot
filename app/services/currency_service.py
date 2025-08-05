# Se importa requests para realizar peticiones HTTP a la API de conversión
import requests

# Se importa os para acceder a las variables de entorno del sistema
import os

# Se importa load_dotenv para cargar las variables definidas en un archivo .env
from dotenv import load_dotenv

# Se cargan las variables de entorno desde el archivo .env
load_dotenv()

# Se obtiene la API key para la conversión de divisas desde las variables de entorno
CURRENCY_API_KEY = os.getenv("CURRENCY_API_KEY")


# Se define la función que realiza la conversión de monedas entre dos divisas
def convert_currency(from_currency: str, to_currency: str, amount: float):
    
    # Se construye la URL con la API key, moneda origen, destino y el monto a convertir
    url = f"https://v6.exchangerate-api.com/v6/{CURRENCY_API_KEY}/pair/{from_currency}/{to_currency}/{amount}"

    # Se realiza una petición GET a la API de tasas de cambio
    response = requests.get(url)

    # Si la respuesta es exitosa, se extraen y devuelven los datos de conversión
    if response.status_code == 200:
        data = response.json()
        return {
            "from": from_currency,
            "to": to_currency,
            "amount": amount,
            "converted": data.get("conversion_result"),
            "rate": data.get("conversion_rate")
        }

    # Si ocurre un error, se devuelve un mensaje de error
    else:
        return {"error": "No se pudo convertir la moneda"}

