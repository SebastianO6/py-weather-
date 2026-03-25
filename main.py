import requests
import json

API_KEY="484b724ce90c57742786a16da9df10af"

def weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    city_name = data["name"]
    city_temp = data["main"]["temp"]

    print(f"The temp of {city_name} is {city_temp}")
 
city = input("Enter city name: ")
weather(city)    




    
