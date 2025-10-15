import os
import requests
from dotenv import load_dotenv


def configure():
    load_dotenv()


def detect_city():
    try:
        response = requests.get("https://ipinfo.io/json")
        if response.ok:
            return response.json().get("city")
    except requests.RequestException:
        return None
    return None


def get_weather(city_name):
    api_key = os.getenv("API_KEY")

    if not api_key:
        print("❌ Missing API key. Please check your .env file.\n")
        return

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city_name}&appid={api_key}&units=metric"
    )

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        print(f"\n🌤 Weather in {city_name}:")
        print(f"🌡 Temperature: {data['main']['temp']} °C")
        print(f"💧 Humidity: {data['main']['humidity']} %")
        print(f"🌈 Condition: {data['weather'][0]['description'].title()}\n")

    except requests.exceptions.HTTPError as http_err:
        print(f"⚠️ HTTP error occurred: {http_err}\n")
    except requests.exceptions.RequestException as req_err:
        print(f"⚠️ Network error occurred: {req_err}\n")
    except KeyError:
        print("⚠️ Could not retrieve weather data. Check city name or API key.\n")


def main():
    configure()
    print("🌦️  ===== Welcome to Weatheria — Your Personal Weather App =====\n")

    while True:
        city_name = input(
            "🏙️  Enter city name (leave blank for current location, type 'exit' to quit): "
        ).strip()

        if city_name.lower() == "exit":
            print("\n👋 Goodbye! Stay weather-wise!")
            break

        if not city_name:
            city_name = detect_city()
            if city_name:
                print(f"📍 Using your current location: {city_name}")
            else:
                city_name = input("❌ Could not detect location. Please enter a city: ").strip()
                if city_name.lower() == "exit":
                    print("\n👋 Goodbye! Stay weather-wise!")
                    break

        get_weather(city_name)


if __name__ == "__main__":
    main()
