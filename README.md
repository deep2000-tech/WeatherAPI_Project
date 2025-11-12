# Weather API App (Python)

A simple Python project that fetches real-time weather data using the **OpenWeatherMap API**.  
The app displays temperature, humidity, wind speed, and sunrise/sunset times for any city entered by the user.

---

## Features
- Fetches real-time weather details from OpenWeatherMap.
- Displays temperature, humidity, and wind speed.
- Converts sunrise and sunset timestamps to readable format.
- Handles invalid city names or API key errors gracefully.

---

## Technologies Used
- **Python**
- **Requests Library**
- **Datetime Module**
- **OpenWeatherMap API**

---

## How to Run
1. Clone or download this repository:
   ```bash
   git clone https://github.com/your-username/WeatherAPI_Project.git

2.Navigate to the folder:

cd WeatherAPI_Project


3.Install dependencies (if not already installed):

pip install requests


4.Replace "your_api_key_here" in the code with your actual OpenWeatherMap API key.

5.Run the program:

python weather_app.py


6.Enter any city name when prompted.

# Example Output
Enter your city: Callifornia

Weather in California,US:
Temperature:14.1°C (Feels like:12.58)°C:
Description:Clear sky
Humidity:39%
Wind Speed:5.14m/s
Sunrise:17:14 and Sunset:03:26
