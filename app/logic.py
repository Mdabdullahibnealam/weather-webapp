import requests, os

OPENWEATHER_KEY = os.getenv("OPENWEATHER_API_KEY", "")
OPENUV_KEY = os.getenv("OPENUV_API_KEY", "")

def get_weather_data(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,precipitation,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=auto"
    return requests.get(url).json()

def get_air_quality(lat, lon):
    if not OPENWEATHER_KEY:
        return {"error": "Missing API key"}
    url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={OPENWEATHER_KEY}"
    return requests.get(url).json()

def get_uv_index(lat, lon):
    if not OPENUV_KEY:
        return {"uv_index": 0, "safe": True, "tip": "Safe outside today."}
    headers = {"x-access-token": OPENUV_KEY}
    url = f"https://api.openuv.io/api/v1/uv?lat={lat}&lng={lon}"
    res = requests.get(url, headers=headers).json()
    uv = res.get("result", {}).get("uv", 0)
    tip = "Low risk. Safe outside." if uv < 3 else "Moderate. Use sunscreen." if uv < 6 else "High. Wear hat, sunscreen, limit sun exposure."
    return {"uv_index": uv, "tip": tip}

def get_health_tips(lat, lon):
    weather = get_weather_data(lat, lon)
    current_temp = weather.get("hourly", {}).get("temperature_2m", [25])[0]

    tips = []
    if current_temp > 30:
        tips.append("Stay hydrated, drink plenty of water.")
    if current_temp < 10:
        tips.append("Wear warm clothes and moisturize your skin.")
    if current_temp >= 15 and current_temp <= 25:
        tips.append("Perfect weather for outdoor activities!")

    return {"tips": tips}
