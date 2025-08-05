# Se importa la librería Streamlit para construir la interfaz web
import streamlit as st

# Se importa la función principal del servicio de chat que procesa el mensaje del usuario
from services.chat_service import process_message

# Se configura la página de la aplicación con título y emoji en la pestaña
st.set_page_config(page_title="Asistente de Viajes ✈️", page_icon="🌍")

# Se establece el título principal visible en la interfaz
st.title("Asistente de Viajes")

# Se presenta una descripción con los servicios que ofrece el asistente
st.markdown("""
Este asistente puede ayudarte con:
- Clima en cualquier ciudad.
- Conversión de monedas.
- Búsqueda de vuelos usando Amadeus (modo sandbox).
""")

# Se crea una caja de texto para que el usuario escriba su consulta
user_input = st.text_input("Escribe tu pregunta:")

# Se ejecuta la consulta cuando el usuario hace clic en el botón y ha escrito algo
if st.button("Consultar") and user_input:

    # Se muestra un indicador de carga mientras se procesa la consulta
    with st.spinner("Procesando..."):
        # Se obtiene la respuesta del servicio procesando el mensaje del usuario
        respuesta = process_message(user_input)

    # Se muestra un título para la sección de respuesta
    st.markdown("### Respuesta:")

    # Se verifica que la respuesta sea un diccionario (estructura esperada)
    if isinstance(respuesta, dict):

        # Se verifica si la respuesta contiene información de vuelos
        if "flights" in respuesta:
            # Se itera sobre cada vuelo en la respuesta
            for flight in respuesta["flights"]:
                # Se agrega una línea divisoria entre vuelos
                st.markdown("---")

                # Se extrae el primer segmento del itinerario del vuelo
                itinerary = flight["itineraries"][0]["segments"][0]

                # Se obtiene el precio total del vuelo y su moneda
                price = flight["price"]["grandTotal"]
                currency = flight["price"]["currency"]

                # Se extraen los datos de salida y llegada
                departure = itinerary["departure"]["at"]
                arrival = itinerary["arrival"]["at"]
                from_airport = itinerary["departure"]["iataCode"]
                to_airport = itinerary["arrival"]["iataCode"]

                # Se obtiene la aerolínea operadora, si está disponible
                airline = itinerary.get("operating", {}).get("carrierCode", "Desconocida")

                # Se formatea la duración del vuelo
                duration = itinerary["duration"].replace("PT", "").lower()

                # Se muestran los datos del vuelo en la interfaz
                st.write(f"**Vuelo {from_airport} ➜ {to_airport}**")
                st.write(f"Aerolínea: {airline}")
                st.write(f"Salida: {departure}")
                st.write(f"Llegada: {arrival}")
                st.write(f"Duración: {duration}")
                st.write(f"Precio total: **${price} {currency}**")

                # Se extrae y muestra la información de equipaje, si está disponible
                equipaje_info = flight["travelerPricings"][0]["fareDetailsBySegment"][0].get("includedCheckedBags", {})
                if "weight" in equipaje_info:
                    st.write(f"Equipaje incluido: {equipaje_info['weight']} {equipaje_info['weightUnit']}")
                elif "quantity" in equipaje_info:
                    st.write(f"Equipaje incluido: {equipaje_info['quantity']} maleta(s)")

        # Se verifica si la respuesta contiene datos del clima
        elif "city" in respuesta and "temperature" in respuesta:
            # Se muestran los datos climáticos de la ciudad consultada
            st.write(f"Ciudad: {respuesta['city']}")
            st.write(f"Temperatura: {respuesta['temperature']}°C")
            st.write(f"Condición: {respuesta['weather']}")
            st.write(f"Humedad: {respuesta['humidity']}%")
            st.write(f"Viento: {respuesta['wind_speed']} m/s")

        # Se verifica si la respuesta contiene datos de conversión de monedas
        elif "from" in respuesta and "to" in respuesta and "converted" in respuesta:
            # Se muestran los resultados de la conversión
            st.write(f"De: {respuesta['from']}")
            st.write(f"A: {respuesta['to']}")
            st.write(f"Monto: {respuesta['amount']}")
            st.write(f"Tasa de cambio: {respuesta['rate']}")
            st.write(f"Total convertido: **{respuesta['converted']} {respuesta['to']}**")

        # Si no se identifica el tipo de respuesta, se muestra el JSON completo
        else:
            st.warning("No se reconoció el tipo de respuesta.")
            st.json(respuesta)

    # Si la respuesta no es un diccionario, se informa de un error inesperado
    else:
        st.error("Respuesta inesperada del servidor.")



