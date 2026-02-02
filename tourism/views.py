from django.shortcuts import render
from django.conf import settings
import requests
import logging
from .attractions_data import TOURIST_ATTRACTIONS, get_city_key

logger = logging.getLogger(__name__)


def get_tourism_data(location):
    """Fetch tourist attractions using curated database (NO API KEY NEEDED)"""
    try:
        # Check if we have curated data for this city
        city_key = get_city_key(location)
        
        if city_key and city_key in TOURIST_ATTRACTIONS:
            attractions_list = TOURIST_ATTRACTIONS[city_key]
            
            # Calculate center coordinates (average of all attractions)
            if attractions_list:
                center_lat = sum(a['latitude'] for a in attractions_list) / len(attractions_list)
                center_lng = sum(a['longitude'] for a in attractions_list) / len(attractions_list)
            else:
                center_lat = 0
                center_lng = 0
            
            # Format attractions for template
            attractions = []
            for attraction in attractions_list:
                # Ensure photo URLs use HTTPS to avoid mixed-content/template filter issues
                raw_photo = attraction.get('photo_url') or ''
                photo_url = raw_photo.replace('http://', 'https://') if raw_photo else ''

                attractions.append({
                    'name': attraction['name'],
                    'description': attraction['description'],
                    'photo_url': photo_url,
                    'latitude': attraction['latitude'],
                    'longitude': attraction['longitude'],
                    'rating': attraction.get('rating', 'N/A'),
                    'address': location,
                    'open_now': None,  # Not available in curated data
                    'wiki_url': f"https://en.wikipedia.org/wiki/{attraction['name'].replace(' ', '_')}",
                })
            
            return {
                'location': location.title(),
                'center_lat': center_lat,
                'center_lng': center_lng,
                'attractions': attractions,
                'source': 'Curated Database'
            }
        else:
            # City not in our database
            logger.info(f"No curated data for {location}")
            return None
            
    except Exception as e:
        logger.exception(f"Error fetching tourism data: {e}")
        return None


def tourism_view(request):
    """Display tourism page"""
    tourism_data = None
    error_message = None
    matched_key = None
    
    if request.method == 'POST':
        location = request.POST.get('location', '').strip()
        if location:
            # Log received location and attempt to resolve a city key
            try:
                matched_key = get_city_key(location)
            except Exception:
                matched_key = None

            tourism_data = get_tourism_data(location)
            if not tourism_data:
                # Provide a clearer message including the normalized key and supported cities
                supported = ", ".join(sorted(TOURIST_ATTRACTIONS.keys()))
                if matched_key:
                    error_message = (
                        f"No attractions found for '{location}'. Normalized key: '{matched_key}'. "
                        f"Supported cities: {supported}."
                    )
                else:
                    error_message = (
                        f"No attractions found for '{location}'. Could not normalize input. "
                        f"Supported cities: {supported}."
                    )
        else:
            error_message = "Please enter a location."
    
    # Provide a list of supported city keys for the template (keeps template logic simple)
    supported_cities = ['paris', 'london', 'tokyo', 'new york', 'hyderabad', 'mumbai', 'delhi']

    context = {
        'tourism_data': tourism_data,
        'error_message': error_message,
        'matched_key': matched_key,
        'supported_cities': supported_cities,
        'debug_mode': getattr(settings, 'DEBUG', False),
    }
    return render(request, 'tourism/tourism.html', context)
