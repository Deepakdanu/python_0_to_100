import requests

city = input("Enter your city: ")

# 1. Exact Geocoding API endpoint
geo_url = "aip-key"
geo = requests.get(geo_url, params={"name": city}).json()

# Extract location details
lat = geo["results"][0]["latitude"]
lon = geo["results"][0]["longitude"]
name = geo["results"][0]["name"]

# 2. Exact Weather Forecast API endpoint
weather_url = "api-key"
data = requests.get(weather_url, params={
    "latitude": lat,
    "longitude": lon,
    "current_weather": True
}).json()

# Extract weather details
temp = data["current_weather"]["temperature"]
wind = data["current_weather"]["windspeed"]

print(f"\nCity: {name}")
print(f"Temp: {temp} °C")
print(f"Wind speed: {wind} km/h")
