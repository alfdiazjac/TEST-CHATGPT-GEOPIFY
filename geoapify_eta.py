import requests

API_KEY = "eea07d046ed54805a870ec0c968b90a9"  # your real key

def get_eta(start_lat, start_lon, end_lat, end_lon, mode="truck"):
    url = "https://api.geoapify.com/v1/routing"
    params = {
        "waypoints": f"{start_lat},{start_lon}|{end_lat},{end_lon}",
        "mode": mode,
        "apiKey": API_KEY
    }
    
    response = requests.get(url, params=params)
    data = response.json()

    # Get route info
    route = data["features"][0]["properties"]["legs"][0]
    distance_m = route["distance"]  # in meters
    time_s = route["time"]  # in seconds
    
    distance_km = distance_m / 1000
    time_min = time_s / 60
    
    print("🚚 Route Info")
    print(f"From: {start_lat},{start_lon}")
    print(f"To:   {end_lat},{end_lon}")
    print(f"Mode: {mode}")
    print(f"Distance: {distance_km:.2f} km")
    print(f"ETA: {time_min:.1f} minutes")

# Example usage
if __name__ == "__main__":
    get_eta(39.7765, -75.3791, 41.863, -71.9072, mode="truck")
