import requests

API_KEY = "b163953a265a1dacd245d48ef3c167f0"

def get_weather(city):

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    res = requests.get(url)
    data = res.json()

    return {
        "city": city,
        "temp": data["main"]["temp"],
        "weather": data["weather"][0]["description"]
    }