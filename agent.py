import requests
from dotenv import load_dotenv
from google import genai

load_dotenv()

def geocode(address):
    url = 'https://nominatim.openstreetmap.org/search'
    params = {"q": address, "format": "json"}
    headers = {"User-Agent": "geocode-learning-demo"}
    response = requests.get(url, params=params, headers=headers, timeout=60)
    
    results = response.json()
    if not results:
        return None
    place = results[0]
    return float(place['lat']), float(place['lon'])


def extract_location_from_text(text):
    client = genai.Client()
    prompt = f"""Extract the location from the following text.
    Return only the street,house number and city, in the origin language. Do not add a translation or explanation. If there is no location, return "NONE".
    Text: {text}
    """
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,

    )
    location = response.output_text.strip()
    return location

text = input("Where are you? ")
#print(geocode(text))
location = extract_location_from_text(text)
print(location)

if location == "NONE":
    print("I couldn't find a location in the sentence.")
else:
    print(geocode(location))
