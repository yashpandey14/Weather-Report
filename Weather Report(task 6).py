# Task 6 - Weather-Report
import json
import urllib.error
import urllib.parse
import urllib.request

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Rime fog", 51: "Light drizzle", 53: "Drizzle",
    55: "Heavy drizzle", 61: "Light rain", 63: "Rain", 65: "Heavy rain",
    71: "Light snow", 73: "Snow", 75: "Heavy snow", 80: "Rain showers",
    81: "Rain showers", 82: "Violent showers", 95: "Thunderstorm",
    96: "Thunderstorm with hail", 99: "Severe thunderstorm with hail",
}


def get_json(url, params):
    full = f"{url}?{urllib.parse.urlencode(params)}"
    with urllib.request.urlopen(full, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def find_city(name):
    data = get_json(GEO_URL, {"name": name, "count": 1})
    results = data.get("results")
    if not results:
        return None
    r = results[0]
    return {"name": r["name"], "country": r.get("country", ""),
            "lat": r["latitude"], "lon": r["longitude"]}


def get_weather(city):
    data = get_json(WEATHER_URL, {
        "latitude": city["lat"], "longitude": city["lon"],
        "current": "temperature_2m,apparent_temperature,relative_humidity_2m,"
                   "wind_speed_10m,weather_code",
    })
    cur = data["current"]
    units = data["current_units"]
    return {
        "temp": f"{cur['temperature_2m']}{units['temperature_2m']}",
        "feels": f"{cur['apparent_temperature']}{units['apparent_temperature']}",
        "humidity": f"{cur['relative_humidity_2m']}{units['relative_humidity_2m']}",
        "wind": f"{cur['wind_speed_10m']} {units['wind_speed_10m']}",
        "condition": WEATHER_CODES.get(cur["weather_code"], "Unknown"),
    }


def report(name):
    """Return (city, weather) or None, handling all failure cases gracefully."""
    try:
        city = find_city(name)
        if city is None:
            print(f"Couldn't find a city called '{name}'. Check the spelling.")
            return None
        return city, get_weather(city)
    except urllib.error.URLError:
        print("Network problem: check your internet connection and try again.")
    except (KeyError, ValueError, TimeoutError):
        print("Got an unexpected response from the weather service.")
    return None


def main():
    print("/// LIVE WEATHER CHECK ///")
    print("Enter a city, or several separated by commas to compare. 'quit' exits.")
    while True:
        raw = input("\nCity: ").strip()
        if raw.lower() == "quit":
            break
        names = [n.strip() for n in raw.split(",") if n.strip()]
        for name in names:
            result = report(name)
            if result:
                city, w = result
                print(f"\n{city['name']}, {city['country']}")
                print(f"  Conditions: {w['condition']}")
                print(f"  Temperature: {w['temp']} (feels like {w['feels']})")
                print(f"  Humidity: {w['humidity']}   Wind: {w['wind']}")


if __name__ == "__main__":
    main()
