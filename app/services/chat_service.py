# Se importan los módulos necesarios para manejo del sistema, JSON, expresiones regulares, peticiones HTTP y variables de entorno
import os
import json
import re
import requests
from dotenv import load_dotenv

# Se importan los servicios específicos de clima, divisas y vuelos
from services import weather_service, currency_service, flight_service

# Se cargan las variables de entorno desde el archivo .env
load_dotenv()

# Se obtiene la API Key de Groq desde las variables de entorno
groq_api_key = os.getenv("GROQ_API_KEY")


# Se define una función para extraer la primera estructura JSON encontrada dentro de un texto plano
def extraer_json(texto):
    try:
        # Se busca una subcadena que empiece y termine con llaves
        match = re.search(r"\{.*\}", texto, re.DOTALL)
        if match:
            # Se convierte esa subcadena en un objeto Python usando json.loads
            return json.loads(match.group(0))
        return None
    except:
        return None


# Se define la función principal que procesa el mensaje del usuario
def process_message(message: str):
    
    # Se construye el prompt para enviar a Groq, indicando que se debe responder en formato JSON
    prompt = f"""
Eres un asistente de viajes. Analiza el mensaje del usuario y responde estrictamente en formato JSON con una de estas intenciones:
"clima", "divisas" o "vuelo".

Ejemplos:
"¿Cuál es el clima en Madrid hoy?" → {{ "intencion": "clima", "ciudad": "Madrid", "pais": "ES" }}
"Convierte 50 USD a EUR" → {{ "intencion": "divisas", "from": "USD", "to": "EUR", "amount": 50 }}
"Busca vuelos de Bogotá a Lima el 2025-12-15" → {{ "intencion": "vuelo", "origen": "BOG", "destino": "LIM", "fecha": "2025-12-15" }}

Mensaje: "{message}"
"""

    # Se definen los encabezados HTTP, incluyendo autorización con Bearer Token
    headers = {
        "Authorization": f"Bearer {groq_api_key}",
        "Content-Type": "application/json"
    }

    # Se construye el cuerpo de la solicitud, usando el modelo LLaMA 3 de Groq
    body = {
        "model": "llama3-8b-8192",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    # Se realiza la solicitud POST al endpoint de Groq
    response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=body)

    # Se verifica si hubo error en la petición HTTP
    if response.status_code != 200:
        return { "error": f"Groq falló: {response.status_code} - {response.text}" }

    try:
        # Se extrae el contenido del mensaje generado por el modelo
        content = response.json()["choices"][0]["message"]["content"]

        # Se intenta extraer un JSON válido desde el contenido textual
        data = extraer_json(content)

        # Si no se pudo extraer JSON, se devuelve el error y el texto bruto
        if not data:
            return { "error": "La IA no devolvió un JSON válido", "raw": content }

        # Se imprimen los datos brutos para depuración
        print("===== RESPUESTA DEL MODELO GROQ =====")
        print(content)
        print("=====================================")

    except Exception as e:
        # En caso de excepción, se informa que la conversión a JSON falló
        return { "error": "La respuesta no pudo ser interpretada como JSON", "raw": content }

    # Se obtiene la intención identificada en el JSON generado
    intencion = data.get("intencion")

    # Se enruta la petición al servicio correspondiente según la intención

    # Si la intención es "clima", se llama al servicio de clima
    if intencion == "clima":
        return weather_service.get_weather(data["ciudad"], data.get("pais", "us"))

    # Si la intención es "divisas", se llama al servicio de conversión de moneda
    elif intencion == "divisas":
        return currency_service.convert_currency(data["from"], data["to"], data["amount"])

    # Si la intención es "vuelo", se llama al servicio de búsqueda de vuelos
    elif intencion == "vuelo":
        return flight_service.get_flights(data["origen"], data["destino"], data["fecha"])

    # Si no se reconoce la intención, se devuelve un error con los datos procesados
    else:
        return { "error": "No se reconoció la intención del mensaje", "data": data }


