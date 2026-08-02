# 🌦️ App_Weather

App_Weather is a simple Python project for retrieving real-time weather information from two different weather services: OpenWeather and Open-Meteo.

The goal of this project is to practice object-oriented programming (OOP), abstract base classes, API integration, and working with JSON responses. Both providers implement the same abstract interface, making it easy to switch between services without changing the application logic.

## Features

- Retrieve current weather data from OpenWeather
- Retrieve current weather data from Open-Meteo
- Demonstrates Abstract Base Classes (ABC)
- Uses inheritance and polymorphism
- Sends HTTP requests with the `requests` library
- Parses JSON responses from REST APIs
- Simple and easy-to-read project structure

## Technologies

- Python 3
- Requests
- REST API
- JSON
- Object-Oriented Programming (OOP)
- Abstract Base Classes (ABC)

## Project Structure

```
App_Weather/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/mersadai/App_Weather.git
```

Move into the project directory:

```bash
cd App_Weather
```

Install the required package:

```bash
pip install -r requirements.txt
```

## Configuration

Create a free API key from OpenWeather:

https://openweathermap.org/api

Replace:

```python
my_token = "YOUR_OPENWEATHER_API_KEY"
```

with your own API key.

Open-Meteo does not require an API key.

## Usage

Run the application:

```bash
python main.py
```

Example:

```python
provider = OpenWeatherProvider(my_token)

weather = provider.get_current_weather(
    lat=35.824723,
    lon=51.001057
)

print(weather)
```

You can also use the Open-Meteo provider:

```python
provider = OpenMeteoProvider()

weather = provider.get_current_weather(
    52.52,
    13.41
)

print(weather)
```

## Future Improvements

- Better error handling
- Weather forecast support
- Air quality information
- Wind speed and pressure
- Command-line interface
- GUI application
- Environment variable support for API keys

## License

This project is licensed under the MIT License.