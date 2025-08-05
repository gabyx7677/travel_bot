# Asistente de Viajes

Asistente conversacional inteligente para ayudarte a:

- Consultar el clima actual de cualquier ciudad.
- Realizar conversiones de divisas al instante.
- Buscar vuelos disponibles (modo sandbox) entre dos destinos usando la API de Amadeus.

Este proyecto integra técnicas de procesamiento de lenguaje natural, consumo de APIs externas y una interfaz visual desarrollada con Streamlit.

## Tecnologías utilizadas

- Python 3.10+
- Streamlit para la interfaz de usuario
- APIs:
  - OpenWeatherMap (clima)
  - ExchangeRate API (divisas)
  - Amadeus API (vuelos)
  - Groq (modelo LLaMA 3 para comprensión del mensaje)
- Dotenv para el manejo de credenciales
- requests para realizar peticiones HTTP


