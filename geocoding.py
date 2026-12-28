import time
import requests


def search(query, area=None):
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": query, "format": "json", "limit": 20, "addressdetails": 1}
    if area:
        south, north, west, east = area
        params["viewbox"] = f"{west},{south},{east},{north}"
        params["bounded"] = 1
    headers = {"User-Agent": "geocode-learning-demo"}

    time.sleep(1)
    response = requests.get(url, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()


def find_home(city, street, house_number):
    cities = search(city)
    if not cities:
        return None
    area = cities[0]["boundingbox"]

    places = search(f"{street} {house_number}, {city}", area)
    if not places:
        return None

    for place in places:
        if place["address"].get("house_number") == house_number:
            return {"lat": float(place["lat"]), "lon": float(place["lon"]), "precision": "exact"}

    place = places[0]
    return {"lat": float(place["lat"]), "lon": float(place["lon"]), "precision": "street"}


def find_addresses(addresses):
    results = []
    for city, street, house_number in addresses:
        results.append(find_home(city, street, house_number))
    return results
