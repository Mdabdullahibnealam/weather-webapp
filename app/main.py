from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.logic import get_weather_data, get_air_quality, get_uv_index, get_health_tips

app = FastAPI()

# Serve static frontend
app.mount("/", StaticFiles(directory="static", html=True), name="static")

@app.get("/api/weather")
def weather(lat: float, lon: float):
    return get_weather_data(lat, lon)

@app.get("/api/air_quality")
def air_quality(lat: float, lon: float):
    return get_air_quality(lat, lon)

@app.get("/api/uv_index")
def uv(lat: float, lon: float):
    return get_uv_index(lat, lon)

@app.get("/api/health_tips")
def health(lat: float, lon: float):
    return get_health_tips(lat, lon)
