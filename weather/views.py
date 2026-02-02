from django.shortcuts import render
from django.conf import settings
import requests
from datetime import datetime


def get_weather_data(location):
    """Fetch weather data from OpenWeatherMap API"""
    api_key = settings.OPENWEATHER_API_KEY
    
    # Get current weather
    current_url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
    
    # Get 7-day forecast
    forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={location}&appid={api_key}&units=metric"
    
    try:
        current_response = requests.get(current_url)
        forecast_response = requests.get(forecast_url)
        
        if current_response.status_code == 200 and forecast_response.status_code == 200:
            current_data = current_response.json()
            forecast_data = forecast_response.json()
            
            # Process current weather
            weather_info = {
                'location': current_data['name'],
                'country': current_data['sys']['country'],
                'temperature': round(current_data['main']['temp']),
                'feels_like': round(current_data['main']['feels_like']),
                'humidity': current_data['main']['humidity'],
                'pressure': current_data['main']['pressure'],
                'wind_speed': current_data['wind']['speed'],
                'description': current_data['weather'][0]['description'].title(),
                'icon': current_data['weather'][0]['icon'],
                'sunrise': datetime.fromtimestamp(current_data['sys']['sunrise']).strftime('%H:%M'),
                'sunset': datetime.fromtimestamp(current_data['sys']['sunset']).strftime('%H:%M'),
            }
            
            # Process 7-day forecast (group by day)
            forecast_list = []
            processed_dates = set()
            
            for item in forecast_data['list']:
                date = datetime.fromtimestamp(item['dt']).strftime('%Y-%m-%d')
                
                if date not in processed_dates and len(forecast_list) < 7:
                    forecast_list.append({
                        'date': datetime.fromtimestamp(item['dt']).strftime('%a, %b %d'),
                        'temp_max': round(item['main']['temp_max']),
                        'temp_min': round(item['main']['temp_min']),
                        'description': item['weather'][0]['description'].title(),
                        'icon': item['weather'][0]['icon'],
                        'humidity': item['main']['humidity'],
                    })
                    processed_dates.add(date)
            
            # Weather recommendations
            recommendations = []
            if weather_info['temperature'] > 30:
                recommendations.append("It's hot! Stay hydrated and use sunscreen.")
            elif weather_info['temperature'] < 10:
                recommendations.append("It's cold! Wear warm clothes.")
            
            if weather_info['humidity'] > 80:
                recommendations.append("High humidity! It might feel uncomfortable.")
            
            if 'rain' in weather_info['description'].lower():
                recommendations.append("Rain expected! Carry an umbrella.")
            
            weather_info['recommendations'] = recommendations
            weather_info['forecast'] = forecast_list
            
            return weather_info
        else:
            return None
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        return None


def weather_view(request):
    """Display weather page"""
    weather_data = None
    error_message = None
    
    if request.method == 'POST':
        location = request.POST.get('location', '').strip()
        if location:
            weather_data = get_weather_data(location)
            if not weather_data:
                error_message = "Location not found. Please try again."
        else:
            error_message = "Please enter a location."
    
    context = {
        'weather_data': weather_data,
        'error_message': error_message,
    }
    return render(request, 'weather/weather.html', context)
