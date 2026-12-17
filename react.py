
from dotenv import load_dotenv
import requests
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_tavily import TavilySearch

import requests
load_dotenv()

@tool
def cesius_to_fareheat(num:float)->float:
    """takes a num value,which is in celsius 
        returns the value in farenheit """
    fahrenheit = (num * 9/5) + 32
    return fahrenheit
    


@tool
def weathersearch(city: str) -> float:
    """Get the current temperature in Celsius for a given city."""

    # Get city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1, "language": "en"},
        timeout=15
    )
    geo_response.raise_for_status()

    geo_data = geo_response.json()

    if not geo_data.get("results"):
        raise ValueError(f"City not found: {city}")

    location = geo_data["results"][0]

    # Get weather
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_response = requests.get(
        weather_url,
        params={
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "current": "temperature_2m"
        },
        timeout=15
    )
    weather_response.raise_for_status()

    weather_data = weather_response.json()

    # Return only temperature as float
    return float(weather_data["current"]["temperature_2m"])


        
tools=[cesius_to_fareheat,weathersearch]
llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite").bind_tools(tools)









