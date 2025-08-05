# Se importan los módulos necesarios para realizar peticiones HTTP, manejar variables de entorno y cargar el archivo .env
import requests
import os
from dotenv import load_dotenv

# Se cargan las variables de entorno desde el archivo .env
load_dotenv()

# Se obtienen las credenciales de la API de Amadeus desde las variables de entorno
CLIENT_ID = os.getenv("AMADEUS_CLIENT_ID")
CLIENT_SECRET = os.getenv("AMADEUS_CLIENT_SECRET")


# Se define una función para obtener el token de acceso a la API de Amadeus
def get_access_token():
    url = "https://test.api.amadeus.com/v1/security/oauth2/token"  # Endpoint para autenticación
    headers = { "Content-Type": "application/x-www-form-urlencoded" }  # Tipo de contenido para autenticación
    data = {
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }

    # Se realiza la petición POST para obtener el token
    response = requests.post(url, headers=headers, data=data)

    # Si la respuesta es exitosa, se extrae y devuelve el token
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        # Si hay error, se imprime el detalle en consola
        print("===== ERROR TOKEN AMADEUS =====")
        print("Código:", response.status_code)
        print("Respuesta:", response.text)
        print("================================")
        return None


# Se define la función principal para consultar vuelos
def get_flights(origin: str, destination: str, date: str):
    
    # Se obtiene el token de autenticación
    token = get_access_token()
    
    # Si no se pudo obtener el token, se retorna un error
    if not token:
        return {"error": "No se pudo obtener el token de Amadeus"}

    # Se define el endpoint de búsqueda de vuelos
    url = "https://test.api.amadeus.com/v2/shopping/flight-offers"

    # Se definen los encabezados HTTP incluyendo el token de autorización
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Se construye el cuerpo de la solicitud con los datos de origen, destino y fecha
    body = {
        "currencyCode": "USD",
        "originDestinations": [
            {
                "id": "1",
                "originLocationCode": origin,
                "destinationLocationCode": destination,
                "departureDateTimeRange": {
                    "date": date
                }
            }
        ],
        "travelers": [
            {
                "id": "1",
                "travelerType": "ADULT"
            }
        ],
        "sources": ["GDS"],
        "searchCriteria": {
            "maxFlightOffers": 5,
            "flightFilters": {
                "cabinRestrictions": [],
                "carrierRestrictions": {},
                "connectionRestriction": {
                    "nonStop": False
                }
            }
        }
    }

    # Se envía la solicitud POST a Amadeus con el cuerpo definido
    response = requests.post(url, headers=headers, json=body)

    # Si la respuesta es exitosa, se devuelve la lista de vuelos encontrados
    if response.status_code == 200:
        data = response.json()
        return {"flights": data.get("data", [])}

    # Si hay error en la respuesta, se devuelve el código de error y el detalle
    else:
        return {
            "error": f"No se pudieron obtener los vuelos. Código: {response.status_code}",
            "detalle": response.text
        }


