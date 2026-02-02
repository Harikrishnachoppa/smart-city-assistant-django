from django.shortcuts import render
from django.conf import settings
from weather.views import get_weather_data
from healthcare.views import get_hospitals_data
from tourism.views import get_tourism_data
from .models import SearchHistory


def home_view(request):
    """Display home page"""
    return render(request, 'dashboard/home.html')


def dashboard_view(request):
    """Display combined smart city dashboard"""
    weather_data = None
    hospitals_data = None
    tourism_data = None
    error_message = None
    
    if request.method == 'POST':
        location = request.POST.get('location', '').strip()
        if location:
            # Fetch all data
            weather_data = get_weather_data(location)
            hospitals_data = get_hospitals_data(location)
            tourism_data = get_tourism_data(location)
            
            if not weather_data and not hospitals_data and not tourism_data:
                error_message = "Location not found. Please try again."
            else:
                # Save to search history
                SearchHistory.objects.create(
                    location=location,
                    weather_json=weather_data,
                    hospitals_json=hospitals_data,
                    tourism_json=tourism_data,
                )
        else:
            error_message = "Please enter a location."
    
    context = {
        'weather_data': weather_data,
        'hospitals_data': hospitals_data,
        'tourism_data': tourism_data,
        'error_message': error_message,
    }
    return render(request, 'dashboard/dashboard.html', context)
