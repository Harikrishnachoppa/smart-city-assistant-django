# Curated tourist attractions database (no API needed)
# This contains real, popular tourist attractions for major cities

TOURIST_ATTRACTIONS = {
    'paris': [
        {
            'name': 'Eiffel Tower',
            'description': 'Iconic iron lattice tower built in 1889, offering panoramic views of Paris from its three observation decks.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/85/Tour_Eiffel_Wikimedia_Commons_%28cropped%29.jpg/400px-Tour_Eiffel_Wikimedia_Commons_%28cropped%29.jpg',
            'latitude': 48.8584, 'longitude': 2.2945,
            'rating': 4.7,
        },
        {
            'name': 'Louvre Museum',
            'description': 'World\'s largest art museum featuring thousands of works including the Mona Lisa and Venus de Milo.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/66/Louvre_Museum_Wikimedia_Commons.jpg/400px-Louvre_Museum_Wikimedia_Commons.jpg',
            'latitude': 48.8606, 'longitude': 2.3376,
            'rating': 4.8,
        },
        {
            'name': 'Notre-Dame Cathedral',
            'description': 'Medieval Catholic cathedral known for its French Gothic architecture, rose windows, and flying buttresses.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Notre-Dame_de_Paris_2013-07-24.jpg/400px-Notre-Dame_de_Paris_2013-07-24.jpg',
            'latitude': 48.8529, 'longitude': 2.3500,
            'rating': 4.7,
        },
    ],
    'london': [
        {
            'name': 'Big Ben',
            'description': 'Iconic clock tower at the north end of the Palace of Westminster, one of London\'s most famous landmarks.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/9/93/Clock_Tower_-_Palace_of_Westminster%2C_London_-_May_2007.jpg/400px-Clock_Tower_-_Palace_of_Westminster%2C_London_-_May_2007.jpg',
            'latitude': 51.5007, 'longitude': -0.1246,
            'rating': 4.6,
        },
        {
            'name': 'Tower of London',
            'description': 'Historic castle founded in 1066, home to the Crown Jewels and a UNESCO World Heritage Site.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/a/aa/Tower_of_London_viewed_from_the_River_Thames.jpg/400px-Tower_of_London_viewed_from_the_River_Thames.jpg',
            'latitude': 51.5081, 'longitude': -0.0759,
            'rating': 4.6,
        },
        {
            'name': 'British Museum',
            'description': 'World-famous museum of human history, art and culture with over 8 million works in its permanent collection.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/British_Museum_from_NE_2.JPG/400px-British_Museum_from_NE_2.JPG',
            'latitude': 51.5194, 'longitude': -0.1270,
            'rating': 4.7,
        },
    ],
    'tokyo': [
        {
            'name': 'Senso-ji Temple',
            'description': 'Tokyo\'s oldest temple founded in 628 AD, featuring a massive paper lantern and traditional architecture.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/Senso-ji_Temple_Tokyo.jpg/400px-Senso-ji_Temple_Tokyo.jpg',
            'latitude': 35.7147, 'longitude': 139.7966,
            'rating': 4.5,
        },
        {
            'name': 'Tokyo Skytree',
            'description': 'Broadcasting and observation tower, the tallest structure in Japan at 634 meters with stunning city views.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/d5/TokyoSkyTree_LC_April2012.jpg/400px-TokyoSkyTree_LC_April2012.jpg',
            'latitude': 35.7101, 'longitude': 139.8107,
            'rating': 4.4,
        },
        {
            'name': 'Meiji Shrine',
            'description': 'Shinto shrine dedicated to Emperor Meiji and Empress Shoken, surrounded by a peaceful forested area.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/Meiji_Shrine_2012.JPG/400px-Meiji_Shrine_2012.JPG',
            'latitude': 35.6764, 'longitude': 139.6993,
            'rating': 4.6,
        },
    ],
    'new york': [
        {
            'name': 'Statue of Liberty',
            'description': 'Colossal neoclassical sculpture gifted by France, symbolizing freedom and democracy.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/a/a1/Statue_of_Liberty_7.jpg/400px-Statue_of_Liberty_7.jpg',
            'latitude': 40.6892, 'longitude': -74.0445,
            'rating': 4.7,
        },
        {
            'name': 'Central Park',
            'description': 'Urban park in Manhattan offering green spaces, lakes, theaters, playgrounds, and recreational facilities.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/f/f1/Bow_Bridge_Central_Park.jpg/400px-Bow_Bridge_Central_Park.jpg',
            'latitude': 40.7829, 'longitude': -73.9654,
            'rating': 4.8,
        },
        {
            'name': 'Empire State Building',
            'description': 'Iconic Art Deco skyscraper with observation decks offering 360-degree views of New York City.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/c7/Empire_State_Building_from_the_Top_of_the_Rock.jpg/400px-Empire_State_Building_from_the_Top_of_the_Rock.jpg',
            'latitude': 40.7484, 'longitude': -73.9857,
            'rating': 4.7,
        },
    ],
    'hyderabad': [
        {
            'name': 'Charminar',
            'description': 'Historic monument and mosque built in 1591, featuring four grand arches and a symbol of Hyderabad.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/b/bb/Charminar_Hyderabad_1.jpg/400px-Charminar_Hyderabad_1.jpg',
            'latitude': 17.3616, 'longitude': 78.4747,
            'rating': 4.3,
        },
        {
            'name': 'Golconda Fort',
            'description': 'Ruined fortress from the medieval period known for its acoustic architecture and historical significance.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/64/Golconda_fort%2C_Hyderabad.jpg/400px-Golconda_fort%2C_Hyderabad.jpg',
            'latitude': 17.3833, 'longitude': 78.4011,
            'rating': 4.4,
        },
        {
            'name': 'Hussain Sagar Lake',
            'description': 'Heart-shaped lake with a massive Buddha statue in the center, popular for boat rides and recreation.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Buddha_statue_in_Hyderabad.jpg/400px-Buddha_statue_in_Hyderabad.jpg',
            'latitude': 17.4239, 'longitude': 78.4738,
            'rating': 4.2,
        },
    ],
    'mumbai': [
        {
            'name': 'Gateway of India',
            'description': 'Iconic arch monument built in 1924, overlooking the Arabian Sea and a major tourist attraction.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Mumbai_03-2016_10_Gateway_of_India.jpg/400px-Mumbai_03-2016_10_Gateway_of_India.jpg',
            'latitude': 18.9220, 'longitude': 72.8347,
            'rating': 4.5,
        },
        {
            'name': 'Marine Drive',
            'description': '3.6 km long boulevard along the coast, offering stunning sunset views and a vibrant promenade.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Marine_Drive%2C_Mumbai.jpg/400px-Marine_Drive%2C_Mumbai.jpg',
            'latitude': 18.9432, 'longitude': 72.8236,
            'rating': 4.6,
        },
        {
            'name': 'Elephanta Caves',
            'description': 'UNESCO World Heritage Site featuring rock-cut temples dedicated to Hindu god Shiva, dating to 5th-8th centuries.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Elephanta_Caves.jpg/400px-Elephanta_Caves.jpg',
            'latitude': 18.9633, 'longitude': 72.9315,
            'rating': 4.3,
        },
    ],
    'delhi': [
        {
            'name': 'Red Fort',
            'description': 'Historic Mughal fortification and UNESCO World Heritage Site, built from red sandstone in 1648.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/5/52/Red_Fort_in_Delhi_03-2016_img3.jpg/400px-Red_Fort_in_Delhi_03-2016_img3.jpg',
            'latitude': 28.6562, 'longitude': 77.2410,
            'rating': 4.3,
        },
        {
            'name': 'Qutub Minar',
            'description': 'UNESCO World Heritage Site, a 73-meter tall victory tower and the tallest brick minaret in the world.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/5/50/Qutb_Minar_2011.jpg/400px-Qutb_Minar_2011.jpg',
            'latitude': 28.5244, 'longitude': 77.1855,
            'rating': 4.4,
        },
        {
            'name': 'India Gate',
            'description': 'War memorial arch dedicated to soldiers who died in World War I, surrounded by large lawns.',
            'photo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/3/34/India_Gate_in_New_Delhi_03-2016.jpg/400px-India_Gate_in_New_Delhi_03-2016.jpg',
            'latitude': 28.6129, 'longitude': 77.2295,
            'rating': 4.6,
        },
    ],
}

def get_city_key(location):
    """Normalize city name to match database keys"""
    location_lower = location.lower().strip()
    
    # Direct matches
    if location_lower in TOURIST_ATTRACTIONS:
        return location_lower
    
    # Common variations
    variations = {
        'new york city': 'new york',
        'nyc': 'new york',
        'ny': 'new york',
        'hyd': 'hyderabad',
        'bombay': 'mumbai',
        'new delhi': 'delhi',
    }
    
    return variations.get(location_lower)
