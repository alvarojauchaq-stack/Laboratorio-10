# components/weather_adapter.py
import requests
from fastapi import HTTPException
from typing import Dict, Any

class WeatherAdapter:
    """
    Componente para obtener clima desde OpenWeatherMap.
    """

    def __init__(self, api_key: str, base_url: str = "https://api.openweathermap.org/data/2.5/weather"):
        self.api_key = api_key
        self.base_url = base_url

    def get_weather(self, city: str) -> Dict[str, Any]:
        params = {"q": city, "appid": self.api_key, "units": "metric", "lang": "es"}
        try:
            resp = requests.get(self.base_url, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            return {
                "ciudad": data.get("name"),
                "temperatura": data.get("main", {}).get("temp"),
                "descripcion": data.get("weather", [{}])[0].get("description", "")
            }
        except requests.exceptions.RequestException as e:
            raise HTTPException(status_code=500, detail=f"Error al obtener datos del clima: {e}")






