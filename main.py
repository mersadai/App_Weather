import requests
from abc import ABC, abstractmethod


# -------token------
my_token = "YOUR_OPENWEATHER_API_KEY"
# ------------------------


# ------abc class------
class WeatherAbstract(ABC):

    @abstractmethod
    def get_current_weather(self, lat, lon):
        pass
# ------------------------


# ------open weather------
class OpenWeatherProvider(WeatherAbstract):

    api = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self , token):
        self.token = token

    def get_current_weather(self, lat, lon):
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.token,
            "units": "metric",
        }
        response = requests.get(self.api, params)

        return response.json()
# ------------------------


# ------open meteo------
class OpenMeteoProvider(WeatherAbstract):
    api = "https://api.open-meteo.com/v1/forecast"

    def get_current_weather(self, lat, lon):

        params = {
            "latitude":lat,
            "longitude":lon,
            "current":"temperature_2m"
        }

        response = requests.get(self.api, params)

        return response.json()
# ------------------------


# -------run------
if __name__ == "__main__":
    provider = OpenWeatherProvider(my_token)
    print(provider.get_current_weather(lat=35.82472320684597, lon=51.00105750513447))

    provider2 = OpenMeteoProvider()
    print(provider2.get_current_weather(52.52,13.41))
# ------------------------