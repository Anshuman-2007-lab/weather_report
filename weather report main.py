import requests


# Open-Meteo API URLs
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


# Find City Coordinates
def get_city_coordinates(city_name):

    params = {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    results = data.get("results", [])

    if not results:
        print("Error: City not found!")
        return None

    city = results[0]

    return {
        "name": city["name"],
        "country": city.get("country", "Unknown"),
        "latitude": city["latitude"],
        "longitude": city["longitude"]
    }


# Get Weather Forecast
def get_weather(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_probability_max,"
            "wind_speed_10m_max"
        ),
        "timezone": "auto",
        "forecast_days": 1
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()
    return response.json()


# Display Weather Report
def display_weather(city, weather):

    daily = weather["daily"]

    date = daily["time"][0]
    max_temp = daily["temperature_2m_max"][0]
    min_temp = daily["temperature_2m_min"][0]
    rain_chance = daily["precipitation_probability_max"][0]
    wind_speed = daily["wind_speed_10m_max"][0]

    print("\n========== WEATHER REPORT ==========")
    print("City:", city["name"])
    print("Country:", city["country"])
    print("Date:", date)
    print("------------------------------------")
    print("Maximum Temperature:", max_temp, "°C")
    print("Minimum Temperature:", min_temp, "°C")
    print("Chance of Rain:", rain_chance, "%")
    print("Maximum Wind Speed:", wind_speed, "km/h")
    print("====================================")


# Main Program
def main():

    print("Welcome to Weather Report!")

    city_name = input("\nEnter city name: ").strip()

    if not city_name:
        print("Error: Please enter a city name.")
        return

    try:
        # Find city coordinates
        city = get_city_coordinates(city_name)

        if city is None:
            return

        print("\nFetching weather information...")

        # Get weather data
        weather = get_weather(
            city["latitude"],
            city["longitude"]
        )

        # Display report
        display_weather(city, weather)

    except requests.exceptions.Timeout:
        print("Error: Server response is too slow. Try again.")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection!")

    except requests.exceptions.RequestException as error:
        print("API Error:", error)

    except (KeyError, IndexError, TypeError, ValueError):
        print("Error: Weather data could not be processed.")


# Run Program
if __name__ == "__main__":
    main()