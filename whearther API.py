import requests
from datetime import datetime

def get_weather(api_key,city):
    base_url=("https://api.openweathermap.org/data/2.5/weather")

    #parameters for the API request
    parameters={
        "q":city,
        "appid":api_key,
        "units": "metric" #use metric units(Censius)
    }

    try:
    #make the API requests
        response=requests.get(base_url,params=parameters, timeout=10)

        print("Request URL:", response.url)
        print("API key length:", len(api_key))
        print("Status code:", response.status_code)
        print("Response body (first 300 chars):", response.text[:300])

    #if API requests was successfully
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 401:
            print("ERROR: 401 Unauthorized — invalid API key. Check your key and activation status.")
        else:
            print(f"Error:Failed to get API requests with status code:{response.status_code}")
        return None
        
    except requests.exceptions.RequestException as e:
        print(f"error:{e}")
        return None

def display_weather(weather_data):

    if not weather_data:
        print("Not display to the weather")
        return
    
    #Extract the relevant information
    city=weather_data.get("name","")
    country=weather_data.get("sys",{}).get("country","")
    temp=weather_data.get("main",{}).get("temp")
    feels_like=weather_data.get("main",{}).get("feels_like")
    humidity=weather_data.get("main").get("humidity")
    wind_speed=weather_data.get("wind").get("speed")
    description=weather_data.get("weather")[0].get("description")

    #convert timestamp to readable date and time
    sunrise_time=datetime.fromtimestamp(weather_data.get("sys").get("sunrise")).strftime("%H:%M")
    sunset_time=datetime.fromtimestamp(weather_data.get("sys").get("sunset")).strftime("%H:%M")

    #print the weather information
    print(f"\nWeather in {city},{country}:")
    print(f"Temperature:{temp}°C (Feels like:{feels_like})°C:")
    print(f"Description:{description.capitalize()}")
    print(f"Humidity:{humidity}%")
    print(f"Wind Speed:{wind_speed}m/s")
    print(f"Sunrise:{sunrise_time} and Sunset:{sunset_time}")

#Replace with your actual API key
api_key="9e1d22e3cf8ff116631566388488787d"

#Get user input yout city
city=input("Enter your city").strip()

#Get weather data
weather_data=get_weather(api_key,city)
display_weather(weather_data)

