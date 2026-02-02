# Smart City Assistant – Backend System

A Django-based backend application that integrates real-time weather, healthcare, and tourism services using external APIs. The system is designed with a modular architecture and follows REST-based communication.

## Features
- Real-time weather data and forecasts using OpenWeatherMap API
- Nearby healthcare facility discovery using Google Places API
- Tourism information module with location-based data
- REST-style backend architecture
- Secure API key handling using environment variables
- Modular Django apps for scalability

## Tech Stack
- Python, Django
- REST APIs
- OpenWeatherMap API
- Google Places API
- SQLite / MySQL
- HTML, CSS (for templates)

## Architecture
- Client–Server model
- Separate Django apps for weather, healthcare, tourism, and dashboard
- External API integration layer
- Database layer for optional logging and history

## Setup Instructions
1. Clone the repository
2. Create a virtual environment
3. Install dependencies from `requirements.txt`
4. Add API keys in environment variables
5. Run Django development server

## Future Enhancements
- Background jobs and schedulers for periodic updates
- Caching API responses for performance
- User authentication and personalization
- Alerts and notification services
