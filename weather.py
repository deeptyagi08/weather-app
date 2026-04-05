import requests

API_KEY = "5a8671128dc8ec529476edb72e70480e"

city = input("enter your city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

data = response.json()

print(data)

if data["cod"] == 200:
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print(f"\nCity: {city}")
    print(f"Temperature: {temp}C")
    print(f"Feels like: {feels_like}C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")
else:
    print("City not found!")
