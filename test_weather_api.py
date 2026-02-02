import requests
from decouple import config

# Test the OpenWeatherMap API
api_key = config('OPENWEATHER_API_KEY')
location = "London"

print(f"Testing OpenWeatherMap API with key: {api_key[:10]}...")
print(f"Location: {location}\n")

# Test current weather endpoint
current_url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
print(f"Requesting: {current_url}\n")

response = requests.get(current_url)

print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"\n✅ SUCCESS! Weather data retrieved:")
    print(f"Location: {data['name']}, {data['sys']['country']}")
    print(f"Temperature: {data['main']['temp']}°C")
    print(f"Feels Like: {data['main']['feels_like']}°C")
    print(f"Weather: {data['weather'][0]['description'].title()}")
    print(f"Humidity: {data['main']['humidity']}%")
    print(f"Wind Speed: {data['wind']['speed']} m/s")
    print(f"Pressure: {data['main']['pressure']} hPa")
    
    # Test forecast endpoint
    print("\n" + "="*50)
    print("Testing 7-Day Forecast API...")
    forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={location}&appid={api_key}&units=metric"
    forecast_response = requests.get(forecast_url)
    
    if forecast_response.status_code == 200:
        forecast_data = forecast_response.json()
        print(f"✅ Forecast data retrieved: {len(forecast_data['list'])} data points")
        print(f"First forecast: {forecast_data['list'][0]['main']['temp']}°C at {forecast_data['list'][0]['dt_txt']}")
    else:
        print(f"❌ Forecast Error: {forecast_response.json()}")
else:
    print(f"\n❌ ERROR: {response.json()}")
