import os
import requests

maps_api_key = os.getenv("MAPS_API_KEY")

url = "https://maps.googleapis.com/maps/api/place/textsearch/json"

params = {
    "query": "coffee shops in Bangalore",
    "key": maps_api_key
}

response = requests.get(url, params=params)

data = response.json()

print("Status:", data.get("status"))
print("First Result:", data.get("results")[0]["name"] if data.get("results") else "No results")