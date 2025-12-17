import streamlit as st
import requests
from dotenv import load_dotenv # type: ignore
import os

load_dotenv()

geocoding_url = os.getenv("URL_GEOCODING_API")
temperature_url = os.getenv("URL_TEMPERATURE_API")

st.set_page_config(page_title="Consulta de Clima - API Open-Meteo", page_icon="🌦️", layout="centered")

st.markdown(
    "<h1 style='text-align: left;'>🌤️ Consulta de Clima - API Open-Meteo</h1>",
    unsafe_allow_html=True
)

st.write("Digite o nome de uma cidade para ver o clima atual e previsão para os próximos dias.")

cidade = st.text_input("🌍 Nome da cidade:", "Parnaíba")

if st.button("🔎 Buscar clima"):
    with st.spinner("Buscando clima..."):
        geo_result = requests.get(f"{geocoding_url}?name={cidade}").json()
        if "results" in geo_result:
            lat = geo_result["results"][0]["latitude"]
            lon = geo_result["results"][0]["longitude"]
            nome = geo_result["results"][0]["name"]
            pais = geo_result["results"][0]["country"]

            temperature_result = requests.get(f"{temperature_url}?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=America%2FBahia").json()
            if "daily" in temperature_result:
                st.subheader(f"🌡️ Previsão para {nome}, {pais}")
                for i in range(len(temperature_result["daily"]["time"])):
                    data = temperature_result["daily"]["time"][i]
                    temp_max = temperature_result["daily"]["temperature_2m_max"][i]
                    temp_min = temperature_result["daily"]["temperature_2m_min"][i]
                    precip = temperature_result["daily"]["precipitation_sum"][i]
                    st.write(f"{data}: 🌡️ Máx {temp_max}°C / Mín {temp_min}°C | ☔ {precip} mm")
        else:
            st.error("Cidade não encontrada! Verifique o nome e tente novamente.")