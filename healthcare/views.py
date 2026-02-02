from django.shortcuts import render
from django.conf import settings
import requests
import logging

logger = logging.getLogger(__name__)


def _mock_hospitals(location, service_type='hospital'):
    """Return mock hospital data for UI/testing when Google key is not provided."""
    # Simple fixed coordinates (centered roughly) and fake hospitals
    center = {'lat': 17.3850, 'lng': 78.4867}  # Hyderabad as example
    # Provide a small variety of mock services depending on requested type
    base_name = service_type.title() if service_type else 'Healthcare'
    hospitals = [
        {
            'name': f'{location} {base_name} Center',
            'address': '1 Example Road',
            'rating': 4.2,
            'latitude': center['lat'] + 0.01,
            'longitude': center['lng'] + 0.01,
            'place_id': 'mock1',
            'phone': '+91-40-00000001',
            'open_now': True,
            'type': service_type,
        },
        {
            'name': f'{location} {base_name} Clinic',
            'address': '2 Sample Avenue',
            'rating': 3.9,
            'latitude': center['lat'] - 0.01,
            'longitude': center['lng'] - 0.01,
            'place_id': 'mock2',
            'phone': '+91-40-00000002',
            'open_now': False,
            'type': service_type,
        },
    ]

    return {
        'location': location,
        'center_lat': center['lat'],
        'center_lng': center['lng'],
        'hospitals': hospitals,
    }


def get_hospitals_data(location, service_type='hospital'):
    """Fetch nearby hospitals using Google Places API. Falls back to mock data if no API key."""
    api_key = getattr(settings, 'GOOGLE_PLACES_API_KEY', '')

    # If no API key is configured or it's clearly a placeholder, return mock data to allow UI testing
    if (not api_key) or api_key.lower().startswith('your-') or 'your' in api_key.lower() or 'replace' in api_key.lower():
        logger.info('No valid GOOGLE_PLACES_API_KEY found - returning mock hospitals data')
        return _mock_hospitals(location, service_type=service_type)

    # First, geocode the location to get lat/lng
    geocode_url = f"https://maps.googleapis.com/maps/api/geocode/json?address={location}&key={api_key}"

    try:
        geocode_response = requests.get(geocode_url, timeout=10)

        if geocode_response.status_code == 200:
            geocode_data = geocode_response.json()

            # If Google returns a successful geocode, continue; otherwise fall back to mock data
            if geocode_data.get('status') == 'OK' and geocode_data.get('results'):
                lat = geocode_data['results'][0]['geometry']['location']['lat']
                lng = geocode_data['results'][0]['geometry']['location']['lng']

                # Search for nearby hospitals
                # Map our service_type to a Places API 'type' or use keyword
                type_map = {
                    'hospital': 'hospital',
                    'pharmacy': 'pharmacy',
                    'clinic': 'hospital',
                    'doctor': 'doctor',
                }
                places_type = type_map.get(service_type, 'hospital')

                places_url = f"https://maps.googleapis.com/maps/api/place/nearbysearch/json?location={lat},{lng}&radius=5000&type={places_type}&key={api_key}"

                places_response = requests.get(places_url, timeout=10)

                if places_response.status_code == 200:
                    places_data = places_response.json()

                    hospitals = []
                    for place in places_data.get('results', [])[:15]:  # Limit to 15 results
                        hospital_info = {
                            'name': place.get('name'),
                            'address': place.get('vicinity'),
                            'rating': place.get('rating', 'N/A'),
                            'latitude': place['geometry']['location']['lat'],
                            'longitude': place['geometry']['location']['lng'],
                            'place_id': place.get('place_id'),
                            'type': service_type,
                        }

                        # Get additional details like opening hours and phone
                        details_url = f"https://maps.googleapis.com/maps/api/place/details/json?place_id={place.get('place_id')}&fields=formatted_phone_number,opening_hours&key={api_key}"
                        details_response = requests.get(details_url, timeout=10)

                        if details_response.status_code == 200:
                            details_data = details_response.json()
                            result = details_data.get('result', {})
                            hospital_info['phone'] = result.get('formatted_phone_number', 'N/A')

                            opening_hours = result.get('opening_hours', {})
                            if opening_hours.get('open_now') is not None:
                                hospital_info['open_now'] = opening_hours.get('open_now')
                            else:
                                hospital_info['open_now'] = None

                        hospitals.append(hospital_info)

                    return {
                        'location': location,
                        'center_lat': lat,
                        'center_lng': lng,
                        'hospitals': hospitals,
                    }

        # If anything failed or Google returned no usable data, log and return mock data
        logger.warning('Geocode/place API did not return valid data; falling back to mock data')
        return _mock_hospitals(location, service_type=service_type)
    except Exception as e:
        logger.exception('Error fetching hospitals data: %s; falling back to mock data', e)
        return _mock_hospitals(location, service_type=service_type)


def healthcare_view(request):
    """Display healthcare page"""
    hospitals_data = None
    error_message = None
    selected_type = 'hospital'
    min_rating = None
    open_now_only = False

    if request.method == 'POST':
        location = request.POST.get('location', '').strip()
        if location:
            # Read optional filters from form
            selected_type = request.POST.get('service_type', 'hospital')
            try:
                min_rating = float(request.POST.get('min_rating')) if request.POST.get('min_rating') else None
            except ValueError:
                min_rating = None
            open_now_only = True if request.POST.get('open_now') == 'on' else False

            hospitals_data = get_hospitals_data(location, service_type=selected_type)
            if hospitals_data:
                # Apply simple client-side filters on returned list
                filtered = []
                for h in hospitals_data.get('hospitals', []):
                    if min_rating and (not isinstance(h.get('rating'), (int, float)) or float(h.get('rating', 0)) < min_rating):
                        continue
                    if open_now_only and not h.get('open_now'):
                        continue
                    filtered.append(h)

                hospitals_data['hospitals'] = filtered
                if not filtered:
                    error_message = "No matching healthcare services found with applied filters."
            if not hospitals_data:
                error_message = "Location not found or no hospitals found nearby."
        else:
            error_message = "Please enter a location."

    context = {
        'hospitals_data': hospitals_data,
        'error_message': error_message,
        'google_maps_api_key': getattr(settings, 'GOOGLE_MAPS_API_KEY', ''),
        'selected_type': selected_type,
        'min_rating': min_rating,
        'open_now_only': open_now_only,
    }
    return render(request, 'healthcare/healthcare.html', context)
