import requests

API_KEY = "3f25a06af2903afdffe7aee8c02ab3d7"

city = input("Enter the name of a municipality: ")

url = "https://api.openweathermap.org/data/2.5/weather"
params = {"q": city, "appid": API_KEY}

response = requests.get(url, params=params)
data = response.json()

if response.status_code == 200:
    description = data["weather"][0]["description"]
    kelvin = data["main"]["temp"]
    celsius = kelvin - 273.15

    print(f"Weather: {description}")
    print(f"Temperature: {celsius} °C")
else:
    print("Could not fetch the weather. Check the city name or API key.")