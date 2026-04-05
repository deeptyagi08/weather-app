import requests 
import tkinter as tk
from tkinter import messagebox

API_KEY = "5a8671128dc8ec529476edb72e70480e"

def get_weather():
    city = city_entry.get()
    if city.strip() == "":
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    data = response.json()

    if data["cod"] != 200:
        messagebox.showerror("Error", "City not found or invalid API key!")
        return
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    result_label.config(
        text=f"City: (city)\n"
             f"Temperature: {temp}C\n"
             f"feels like: {feels}C\n"
             f"humidity: {humidity}%\n"
             f"codition: {condition.capitalize()}"
    )

root = tk.Tk()
root.title("Weather App")
root.geometry("350x350")
root.config(bg="#DCF2FF")

title = tk.Label(root, text="Weather App", font=("Arial", 18, "bold"), bg="#DCF2FF")
title.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 14), width=25)
city_entry.pack(pady=5)

btn = tk.Button(root, text="Get Weather",  font=("Arial", 12), command=get_weather)
btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14), bg="#DCF2FF")
result_label.pack(pady=10)

root.mainloop()