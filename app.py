import streamlit as st
import requests

st.set_page_config(page_title="Prediksi Cuaca Lokal", page_icon="🌤️")

st.title("🌤️ Prediksi Cuaca Lokal Menggunakan API Gratis")

st.write("Masukkan nama kota untuk mendapatkan prediksi cuaca (Open-Meteo API).")

# =============================
# 1. Fungsi ambil koordinat kota
# =============================
def get_coordinates(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"

    response = requests.get(url)
    data = response.json()

    if "results" not in data:
        return None, None

    result = data["results"][0]
    return result["latitude"], result["longitude"]


# =============================
# 2. Fungsi ambil prediksi cuaca
# =============================
def get_weather(lat, lon):
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}&hourly=temperature_2m,relativehumidity_2m,"
        f"windspeed_10m&forecast_days=1&timezone=Asia/Jakarta"
    )

    response = requests.get(url)
    return response.json()


# =============================
# 3. Input kota dari user
# =============================
city = st.text_input("Ketik nama kota (contoh: Jakarta, Bandung, Surabaya)")

if st.button("Prediksi Cuaca"):
    if city.strip() == "":
        st.warning("Masukkan nama kota terlebih dahulu!")
    else:
        lat, lon = get_coordinates(city)

        if lat is None:
            st.error("Kota tidak ditemukan. Coba ketik ulang.")
        else:
            st.success(f"Koordinat ditemukan: Latitude {lat}, Longitude {lon}")

            weather = get_weather(lat, lon)

            st.subheader(f"📍 Prediksi Cuaca Hari Ini di {city.title()}")

            temp = weather["hourly"]["temperature_2m"][0]
            humidity = weather["hourly"]["relativehumidity_2m"][0]
            wind = weather["hourly"]["windspeed_10m"][0]

            st.metric("🌡️ Suhu (°C)", f"{temp} °C")
            st.metric("💧 Kelembapan (%)", f"{humidity} %")
            st.metric("🌬️ Kecepatan Angin (m/s)", f"{wind} m/s")

            # Menampilkan tabel data 24 jam
            st.write("### Data Cuaca 24 Jam:")
            hourly_data = {
                "Jam": weather["hourly"]["time"],
                "Suhu (°C)": weather["hourly"]["temperature_2m"],
                "Kelembapan (%)": weather["hourly"]["relativehumidity_2m"],
                "Angin (m/s)": weather["hourly"]["windspeed_10m"]
            }

            st.dataframe(hourly_data)
