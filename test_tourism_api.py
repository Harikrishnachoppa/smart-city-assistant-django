import sys
import os
import django

# Setup Django environment
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartcity.settings')
django.setup()

from tourism.views import get_tourism_data

print("="*60)
print("Testing Tourism Module (Wikipedia API - No API Key Needed)")
print("="*60)

test_locations = ['Paris', 'London', 'Tokyo', 'New York']

for location in test_locations:
    print(f"\n🔍 Testing: {location}")
    print("-" * 40)
    
    tourism_data = get_tourism_data(location)
    
    if tourism_data:
        print(f"✅ SUCCESS! Found {len(tourism_data['attractions'])} attractions")
        print(f"Location: {tourism_data['location']}")
        print(f"Coordinates: {tourism_data['center_lat']}, {tourism_data['center_lng']}")
        print(f"Data Source: {tourism_data.get('source', 'N/A')}")
        
        print("\nFirst 3 Attractions:")
        for i, attraction in enumerate(tourism_data['attractions'][:3], 1):
            print(f"\n  {i}. {attraction['name']}")
            print(f"     Description: {attraction['description'][:80]}...")
            print(f"     Photo: {'Yes' if attraction['photo_url'] else 'No'}")
            if attraction.get('wiki_url'):
                print(f"     Wiki: {attraction['wiki_url'][:60]}...")
    else:
        print(f"❌ FAILED: No data returned for {location}")

print("\n" + "="*60)
print("Test Complete!")
print("="*60)
